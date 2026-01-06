/**
 * LLM Adapter for Workflow Generation
 * Ollama-only provider - local backend only
 * All HuggingFace and Gemini dependencies removed
 */

export interface LLMMessage {
  role: 'system' | 'user' | 'assistant';
  content: string;
}

export interface LLMOptions {
  model: string;
  temperature?: number;
  maxTokens?: number;
  apiKey?: string;
  stream?: boolean;
}

export interface LLMResponse {
  content: string;
  usage?: {
    promptTokens: number;
    completionTokens: number;
    totalTokens: number;
  };
  model?: string;
  finishReason?: string;
}

// Centralized Ollama backend URL configuration
const OLLAMA_BACKEND_URL = (() => {
  // Better detection: Check for Supabase URL to determine if local
  const supabaseUrl = Deno.env.get("SUPABASE_URL") || "";
  const isLocalSupabase = supabaseUrl.includes("localhost") || 
                          supabaseUrl.includes("127.0.0.1") || 
                          supabaseUrl.includes("54321") ||
                          Deno.env.get("SUPABASE_ENV") === "local";
  
  const envUrl = Deno.env.get('PYTHON_BACKEND_URL');
  
  // If explicitly set, use it (but validate it's not host.docker.internal in production)
  if (envUrl) {
    // In production (Supabase Cloud), host.docker.internal won't work
    if (!isLocalSupabase && envUrl.includes('host.docker.internal')) {
      console.error('[OLLAMA] ERROR: PYTHON_BACKEND_URL is set to host.docker.internal, but this only works in local Docker. For Supabase Cloud, you need a publicly accessible URL (ngrok, cloudflare tunnel, or deployed backend).');
      return null; // Will trigger error message below
    }
    return envUrl;
  }
  
  // For local Supabase (Docker), use host.docker.internal
  if (isLocalSupabase) {
    return 'http://host.docker.internal:8501';
  }
  
  // Production/Cloud: Must have PYTHON_BACKEND_URL set
  return null;
})();

// Log backend URL at startup
if (OLLAMA_BACKEND_URL) {
  console.log(`[OLLAMA] Backend URL configured: ${OLLAMA_BACKEND_URL}`);
} else {
  console.warn('[OLLAMA] Backend URL not configured - will fail on first request');
}

// Get Ollama model from environment or use default
const DEFAULT_OLLAMA_MODEL = Deno.env.get('OLLAMA_MODEL') || 'qwen2.5:7b';
console.log(`[OLLAMA] Default model: ${DEFAULT_OLLAMA_MODEL}`);

export class LLMAdapter {
  /**
   * Chat with local Ollama backend (ONLY provider)
   */
  async chatOllama(
    messages: LLMMessage[],
    options: LLMOptions
  ): Promise<LLMResponse> {
    // Use centralized backend URL
    const backendUrl = OLLAMA_BACKEND_URL;
    
    if (!backendUrl) {
      const IS_LOCAL = Deno.env.get("SUPABASE_ENV") !== "production";
      const errorMsg = IS_LOCAL
        ? 'PYTHON_BACKEND_URL not set. For local development, set it to http://host.docker.internal:8501 or leave unset to use default.'
        : 'PYTHON_BACKEND_URL environment variable is not set in Supabase secrets.\n\n' +
          'For PRODUCTION (Supabase Cloud):\n' +
          '1. Make your Python backend publicly accessible (use ngrok, cloudflare tunnel, or deploy it)\n' +
          '2. Set the secret: supabase secrets set PYTHON_BACKEND_URL=https://your-public-url.com\n\n' +
          'For LOCAL development:\n' +
          '1. Run: supabase start (if not already running)\n' +
          '2. Set local secret: supabase secrets set PYTHON_BACKEND_URL=http://host.docker.internal:8501\n' +
          '   OR use default (automatically uses host.docker.internal:8501 when running locally)';
      throw new Error(errorMsg);
    }
    
    // Validate URL format
    try {
      const url = new URL(backendUrl);
      const IS_LOCAL = Deno.env.get("SUPABASE_ENV") !== "production";
      
      // Block localhost/127.0.0.1 in production
      if (!IS_LOCAL && (url.hostname === 'localhost' || url.hostname === '127.0.0.1')) {
        throw new Error(
          `PYTHON_BACKEND_URL cannot use localhost (${backendUrl}) in production. ` +
          'Supabase Edge Functions run on remote servers and cannot access localhost. ' +
          'Please use a publicly accessible URL (ngrok, cloudflare tunnel, or deployed URL).'
        );
      }
    } catch (urlError: any) {
      const IS_LOCAL = Deno.env.get("SUPABASE_ENV") !== "production";
      if (urlError.message.includes('localhost') && !IS_LOCAL) {
        throw urlError;
      }
      throw new Error(
        `Invalid PYTHON_BACKEND_URL format: "${backendUrl}". ` +
        'It must be a valid URL (e.g., http://host.docker.internal:8501 for local, https://your-domain.com for production).'
      );
    }
    
    // Map model names to Ollama model names
    const ollamaModelMap: Record<string, string> = {
      'qwen-7b': 'qwen2.5:7b',
      'qwen2.5-7b': 'qwen2.5:7b',
      'qwen': 'qwen2.5:7b',
      'mistral-7b': 'mistral:7b',
      'mistral': 'mistral:7b',
      'llama-3-8b': 'llama3:8b',
      'llama3': 'llama3:8b',
      'codellama-7b': 'codellama:7b',
      'deepseek': 'deepseek-coder:6.7b',
    };
    
    // Use environment variable or default model
    const modelName = ollamaModelMap[options.model.toLowerCase()] || options.model || DEFAULT_OLLAMA_MODEL;
    
    // Convert messages to prompt format for Ollama
    const systemMessage = messages.find(m => m.role === 'system');
    const conversationMessages = messages.filter(m => m.role !== 'system');
    
    // Build prompt
    let prompt = '';
    if (systemMessage) {
      prompt += `${systemMessage.content}\n\n`;
    }
    for (const msg of conversationMessages) {
      prompt += `${msg.role === 'assistant' ? 'Assistant' : 'User'}: ${msg.content}\n\n`;
    }
    prompt += 'Assistant:';
    
    try {
      console.log(`[OLLAMA] Calling backend at ${backendUrl}/chat with model: ${modelName}`);
      
      // Add timeout to fetch call (30s for LLM generation)
      const controller = new AbortController();
      const timeoutId = setTimeout(() => controller.abort(), 30000);
      
      try {
        const response = await fetch(`${backendUrl}/chat`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            prompt: prompt,
            model: modelName,
            system: systemMessage?.content,
            temperature: options.temperature ?? 0.7,
            max_tokens: options.maxTokens || 1500, // Default limit
          }),
          signal: controller.signal,
        });
        
        clearTimeout(timeoutId);

        // Fail-fast: Return clear 503 error if backend is unreachable
        if (!response.ok) {
          const errorText = await response.text();
          if (response.status === 503 || response.status === 502 || response.status === 504) {
            throw new Error(`Ollama backend not reachable at ${backendUrl}. Status: ${response.status}. Error: ${errorText.substring(0, 200)}`);
          }
          throw new Error(`Ollama backend error (${response.status}): ${errorText.substring(0, 200)}`);
        }

        const data = await response.json();
        
        console.log(`[OLLAMA] Success with model: ${modelName}`);
        
        return {
          content: data.response || data.message || '',
          model: data.model || modelName,
          finishReason: 'stop',
          usage: data.metadata ? {
            promptTokens: data.metadata.prompt_eval_count || 0,
            completionTokens: data.metadata.eval_count || 0,
            totalTokens: (data.metadata.prompt_eval_count || 0) + (data.metadata.eval_count || 0),
          } : undefined,
        };
      } catch (fetchError: any) {
        clearTimeout(timeoutId);
        if (fetchError.name === 'AbortError') {
          throw new Error(`Ollama backend timeout: Request exceeded 30s limit. Backend may be slow or unreachable at ${backendUrl}`);
        }
        // Check for connection errors
        if (fetchError.message && (
          fetchError.message.includes('ECONNREFUSED') ||
          fetchError.message.includes('ENOTFOUND') ||
          fetchError.message.includes('network') ||
          fetchError.message.includes('fetch failed')
        )) {
          throw new Error(`Ollama backend not reachable at ${backendUrl}. Check that the Python backend is running and accessible.`);
        }
        throw fetchError;
      }
    } catch (error: any) {
      const errorMsg = error instanceof Error ? error.message : String(error);
      console.error(`[OLLAMA] Error calling backend at ${backendUrl}: ${errorMsg}`);
      // Fail-fast: Return clear error message
      if (errorMsg.includes('not reachable') || errorMsg.includes('ECONNREFUSED') || errorMsg.includes('ENOTFOUND')) {
        throw new Error(`Ollama backend not reachable at ${backendUrl}. Ensure the Python backend is running on port 8501.`);
      }
      throw error;
    }
  }

  /**
   * Main chat method - Ollama only
   */
  async chat(
    provider: 'ollama',
    messages: LLMMessage[],
    options: LLMOptions
  ): Promise<LLMResponse> {
    if (provider !== 'ollama') {
      throw new Error(`Unsupported provider: ${provider}. Only 'ollama' is supported.`);
    }
    return this.chatOllama(messages, options);
  }
}

