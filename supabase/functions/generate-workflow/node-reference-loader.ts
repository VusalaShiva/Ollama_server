/**
 * Load the comprehensive node reference guide for the AI agent
 * 
 * EDGE-RUNTIME SAFE: Uses embedded constant instead of filesystem reads
 * This eliminates ENOENT errors and timeout issues in serverless environments
 */
import { NODE_REFERENCE_CONTENT } from "./node-reference-embedded.ts";

// Cache for node reference content (instant, no I/O)
let nodeReferenceCache: string | null = null;

/**
 * Load node reference - instant return from embedded constant
 * No filesystem I/O, works in all edge runtime environments
 */
export async function loadNodeReference(): Promise<string> {
  // Return cached version if available (instant)
  if (nodeReferenceCache) {
    return nodeReferenceCache;
  }

  // Use embedded content (no filesystem read)
  nodeReferenceCache = NODE_REFERENCE_CONTENT;
  console.log("[NODE_REFERENCE] Node reference loaded from embedded constant (edge-runtime safe)");
  return nodeReferenceCache;
}

