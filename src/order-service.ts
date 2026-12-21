export function processOrder(orderId: string, amount: number): object {
    console.log(`Processing order ${orderId}`);
    return { orderId, status: 'processed', amount };
}

export function cancelOrder(orderId: string): boolean {
    console.log(`Cancelling order ${orderId}`);
    return true;
}