import asyncio
import random
async def cancel_order(order_id):
    await asyncio.sleep(1)  # Simulate some delay
    if random.random() < 0.5:  # Simulate a failure condition
        return {"status": "failure", "reason": "Network error"}
    print(f"Cancelling order {order_id}...")
    return {"status": "success","reason": "Order cancelled successfully"}
async def send_mail(mail_id):
    await asyncio.sleep(1)  # Simulate some delay
    if random.random() < 0.5:  # Simulate a failure condition
        return {"status": "failure", "reason": "SMTP server error"}
    print(f"Sending mail {mail_id}...")
    return {"status": "success","reason": "Mail sent successfully"}
