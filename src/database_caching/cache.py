import json
import logging

import redis
from redis.exceptions import RedisError

from database_caching.config import CACHE_TTL, REDIS_URL


logger = logging.getLogger(__name__)

redis_client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=True,
    socket_connect_timeout=5,
    socket_timeout=5,
    health_check_interval=30)


def check_redis_connection() -> bool:
    try:
        return redis_client.ping()
    except RedisError:
        logger.exception("Redis connection check failed.")
        return False


def set_cache(
    key: str,
    value: dict,
    ttl: int = CACHE_TTL,
) -> bool:
    try:
        serialized_value = json.dumps(value)
        return bool(redis_client.set(key, serialized_value, ex=ttl))
    except (RedisError, TypeError, ValueError):
        logger.exception("Failed to save data in Redis cache.")
        return False


def get_cache(key: str) -> dict | None:
    try:
        cached_value = redis_client.get(key)

        if cached_value is None:
            return None

        return json.loads(cached_value)

    except (RedisError, TypeError, ValueError):
        logger.exception("Failed to retrieve data from Redis cache.")
        return None


def delete_cache(key: str) -> bool:
    try:
        return bool(redis_client.delete(key))
    except RedisError:
        logger.exception("Failed to delete data from Redis cache.")
        return False


def close_redis_connection() -> None:
    redis_client.close()