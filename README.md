# slack-event-handler

## Run locally
```aiignore
export SLACK_BOT_TOKEN=xoxb-your-bot-token
export SLACK_SIGNING_SECRET=your-signing-secret
uvicorn app:api --host 0.0.0.0 --port 3000

ngrok http 3000
https://<your-ngrok-id>.ngrok-free.app/slack/events
```