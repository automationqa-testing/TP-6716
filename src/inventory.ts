export function adjustStock(sku: string, delta: number): number {
    console.log(`Adjusting stock for ${sku} by ${delta}`);
    return delta;
}

export function stockLevel(sku: string): number {
    console.debug(`Reading stock level for ${sku}`);
    return 0;
}