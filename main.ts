// BotArena bidding: unit cost 3 coins; bid cost+1 when capacity allows, else pass.
type Order = { id: string; size: number; ceiling: number };
type Bot = { capacity: number };
type Bid = { orderId: string; amount: number };
export function bid(order: Order, bot: Bot): Bid | null {
  if (bot.capacity < order.size) return null;
  const amount = order.size * 3 + 1;
  return amount <= order.ceiling ? { orderId: order.id, amount } : null;
}
