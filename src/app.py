import os
import logging

from fastapi import FastAPI, Request, HTTPException
from slack_bolt import App
from slack_bolt.adapter.fastapi import SlackRequestHandler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_SIGNING_SECRET = os.getenv("SLACK_SIGNING_SECRET")

if not SLACK_BOT_TOKEN or not SLACK_SIGNING_SECRET:
    raise RuntimeError("Missing SLACK_BOT_TOKEN or SLACK_SIGNING_SECRET")

slack_app = App(
    token=SLACK_BOT_TOKEN,
    signing_secret=SLACK_SIGNING_SECRET,
)

@slack_app.event("app_mention")
def on_app_mention(event, say, logger):
    logger.info(event)
    user = event.get("user", "unknown")
    say(f"Hello <@{user}>")

@slack_app.event("message")
def handle_message_events(body, logger):
    logger.info(body)
api = FastAPI(title="Slack Events Service")
handler = SlackRequestHandler(slack_app)

@api.get("/healthz")
async def healthz():
    return {"status": "ok"}

@api.post("/slack/events")
async def slack_events(req: Request):
    try:
        return await handler.handle(req)
    except Exception as e:
        logger.exception("Slack event handling failed")
        raise HTTPException(status_code=500, detail="internal_error") from e