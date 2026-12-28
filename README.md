# AI Automation Demo

A compact FastAPI prototype demonstrating webhook payload validation, duplicate `order_id` checks, retry logic with backoff, and a placeholder agent triage hook.

## Features
- Payload validation with Pydantic
- Idempotency using `order_id` deduplication
- Retry logic with backoff for CRM sync
- Agent triage hook for `auto_confirm` or `manual_review`

## Setup & Run
```bash
pip install -r requirements.txt
uvicorn app:app --reload
