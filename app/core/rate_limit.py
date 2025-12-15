import time
from fastapi import Request, HTTPException
from collections import defaultdict
from typing import Callable
import redis
from app.core.config import get_settings

# Redis destekli rate-limit; Redis yoksa in-memory fallback (dev ortamı).

settings = get_settings()
_redis_client = None
if settings.redis_url:
    try:
        _redis_client = redis.Redis.from_url(settings.redis_url, decode_responses=True)
        _redis_client.ping()
    except Exception:
        _redis_client = None

BUCKET = defaultdict(list)  # fallback için


def rate_limiter(limit: int, window_seconds: int, scope: str = "default") -> Callable:
    def dependency(request: Request):
        ip = request.client.host if request.client else "unknown"
        key = f"rl:{scope}:{ip}"
        if _redis_client:
            # Redis fixed window
            with _redis_client.pipeline() as pipe:
                pipe.incr(key, 1)
                pipe.expire(key, window_seconds)
                count, _ = pipe.execute()
            if count > limit:
                raise HTTPException(status_code=429, detail="rate_limited")
            return

        # Fallback in-memory
        now = time.time()
        window_start = now - window_seconds
        entries = BUCKET[key]
        BUCKET[key] = [t for t in entries if t > window_start]
        if len(BUCKET[key]) >= limit:
            raise HTTPException(status_code=429, detail="rate_limited")
        BUCKET[key].append(now)

    return dependency
