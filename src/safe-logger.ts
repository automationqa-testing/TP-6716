// Logs only non-PII data — semgrep-pii should not flag these

export function logOrderProcessed(orderId: string): void {
  console.log(`Order processed: ${orderId}`);
}

export function logCacheHit(key: string): void {
  console.log(`Cache hit for key: ${key}`);
}
