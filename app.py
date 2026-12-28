import time
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="AI Automation Demo")

seen_orders = set()


class OrderEvent(BaseModel):
    order_id: str
    status: str
    amount: float = 0.0


def sync_to_crm(order: OrderEvent) -> None:
    retries = 2
    for attempt in range(retries + 1):
        try:
            if order.amount < 0:
                raise ValueError("Invalid amount")
            return
        except Exception:
            if attempt == retries:
                raise
            time.sleep(0.2 * (attempt + 1))


def triage_order(order: OrderEvent) -> str:
    if order.status == "paid" and order.amount <= 5000:
        return "auto_confirm"
    return "manual_review"


@app.post("/webhooks/order")
def handle_order_webhook(
    event: OrderEvent,
    x_webhook_token: str | None = Header(default=None),
):
    if not x_webhook_token:
        raise HTTPException(status_code=401, detail="Missing webhook token")

    if event.order_id in seen_orders:
        return {"status": "duplicate_skipped", "order_id": event.order_id}

    seen_orders.add(event.order_id)
    sync_to_crm(event)
    decision = triage_order(event)
    return {"status": "processed", "order_id": event.order_id, "triage": decision}
