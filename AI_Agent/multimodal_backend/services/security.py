"""
Security Service
Handles API key authentication and rate limiting
Required for public/worldwide access
"""

import logging
import os
import time
from typing import Dict, Optional
from functools import wraps
from collections import defaultdict
from fastapi import HTTPException, Header, Request

logger = logging.getLogger(__name__)


class SecurityService:
    """
    Security service for API authentication and rate limiting
    """
    
    def __init__(self):
        # Load API keys from environment or use default
        self.valid_api_keys = os.getenv(
            "API_KEYS", 
            "your-secret-key-123,another-key-456"
        ).split(",")
        
        # Rate limiting: {ip_address: [request_timestamps]}
        self.rate_limits: Dict[str, list] = defaultdict(list)
        
        # Rate limit config
        self.rate_limit_requests = int(os.getenv("RATE_LIMIT_REQUESTS", "10"))  # requests
        self.rate_limit_window = int(os.getenv("RATE_LIMIT_WINDOW", "60"))  # seconds
        
        logger.info(f"🔒 Security service initialized - {len(self.valid_api_keys)} API keys loaded")
    
    def validate_api_key(self, api_key: Optional[str]) -> bool:
        """
        Validate API key
        
        Args:
            api_key: API key to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not api_key:
            return False
        
        return api_key.strip() in self.valid_api_keys
    
    def check_rate_limit(self, ip_address: str):
        """
        Check if IP address has exceeded rate limit
        
        Args:
            ip_address: Client IP address
            
        Returns:
            (allowed: bool, error_message: Optional[str])
        """
        current_time = time.time()
        
        # Clean old requests outside window
        self.rate_limits[ip_address] = [
            timestamp 
            for timestamp in self.rate_limits[ip_address]
            if current_time - timestamp < self.rate_limit_window
        ]
        
        # Check if limit exceeded
        request_count = len(self.rate_limits[ip_address])
        
        if request_count >= self.rate_limit_requests:
            remaining = int(self.rate_limit_window - (current_time - self.rate_limits[ip_address][0]))
            return False, f"Rate limit exceeded. Try again in {remaining} seconds."
        
        # Add current request
        self.rate_limits[ip_address].append(current_time)
        
        return True, None
    
    def get_client_ip(self, request: Request) -> str:
        """
        Get client IP address from request
        
        Args:
            request: FastAPI request object
            
        Returns:
            Client IP address
        """
        # Check for forwarded IP (from proxy/ngrok)
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            return forwarded_for.split(",")[0].strip()
        
        real_ip = request.headers.get("X-Real-IP")
        if real_ip:
            return real_ip
        
        # Fallback to direct client IP
        if request.client:
            return request.client.host
        
        return "unknown"


# Global security service instance
_security_service: Optional[SecurityService] = None


def get_security_service() -> SecurityService:
    """Get or create security service instance"""
    global _security_service
    if _security_service is None:
        _security_service = SecurityService()
    return _security_service


def require_api_key(func):
    """
    Decorator to require API key authentication
    
    Usage:
        @require_api_key
        async def my_endpoint(request: Request, ...):
            ...
    """
    @wraps(func)
    async def wrapper(*args, request: Request = None, api_key: str = Header(None, alias="X-API-Key"), **kwargs):
        security = get_security_service()
        
        # Get API key from header or query
        if not api_key:
            api_key = request.query_params.get("api_key") if request else None
        
        if not security.validate_api_key(api_key):
            raise HTTPException(
                status_code=401,
                detail="Invalid or missing API key. Include 'X-API-Key' header or 'api_key' query parameter."
            )
        
        return await func(*args, request=request, **kwargs)
    return wrapper


def rate_limit(max_requests: int = 10, window_seconds: int = 60):
    """
    Decorator for rate limiting
    
    Args:
        max_requests: Maximum requests per window
        window_seconds: Time window in seconds
        
    Usage:
        @rate_limit(max_requests=10, window_seconds=60)
        async def my_endpoint(request: Request, ...):
            ...
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, request: Request = None, **kwargs):
            if not request:
                # Try to find request in args
                for arg in args:
                    if isinstance(arg, Request):
                        request = arg
                        break
            
            if not request:
                logger.warning("Rate limit decorator used without Request object")
                return await func(*args, **kwargs)
            
            security = get_security_service()
            client_ip = security.get_client_ip(request)
            
            # Temporarily override rate limit settings
            original_max = security.rate_limit_requests
            original_window = security.rate_limit_window
            
            security.rate_limit_requests = max_requests
            security.rate_limit_window = window_seconds
            
            allowed, error_msg = security.check_rate_limit(client_ip)
            
            # Restore original settings
            security.rate_limit_requests = original_max
            security.rate_limit_window = original_window
            
            if not allowed:
                raise HTTPException(
                    status_code=429,
                    detail=error_msg or "Rate limit exceeded"
                )
            
            return await func(*args, request=request, **kwargs)
        return wrapper
    return decorator

