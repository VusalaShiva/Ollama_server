// API Configuration for RTX 4090 AI Backend
// This file configures how your React app connects to the backend server

export const API_CONFIG = {
  // Backend server URL
  // For local testing: http://localhost:8501
  // For production: http://your-backend-url:8501 (from worldwide access setup)
  BASE_URL: import.meta.env.VITE_API_BASE_URL || "http://localhost:8501",
  
  // API key for authentication (if security is enabled)
  // Leave empty if security is not enabled yet
  // Get this from backend security setup (worldwide-access/05-SECURITY_SETUP.md)
  API_KEY: import.meta.env.VITE_API_KEY || "",
};

// Development vs Production mode
export const isDevelopment = import.meta.env.DEV;

// Get API URL (automatically switches between local and production)
export const getApiUrl = () => {
  // In development, always use localhost
  if (isDevelopment) {
    return "http://localhost:8501";
  }
  // In production, use configured URL
  return API_CONFIG.BASE_URL;
};

// Helper to check if API key is configured
export const hasApiKey = () => {
  return API_CONFIG.API_KEY && API_CONFIG.API_KEY.length > 0;
};

// Get API headers (includes API key if configured)
export const getApiHeaders = (): HeadersInit => {
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
  };
  
  // Add API key if configured
  if (hasApiKey()) {
    headers['X-API-Key'] = API_CONFIG.API_KEY;
  }
  
  return headers;
};

