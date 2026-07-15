from .client import redis

async def set(key: str, value: str, ex: int):
    redis.set(key, value, ex=ex)


async def get(key: str):
    return redis.get(key)


async def delete(key: str):
    redis.delete(key)