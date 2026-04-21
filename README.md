# slack-event-handler

## Run locally
```aiignore
export SLACK_BOT_TOKEN=
export SLACK_SIGNING_SECRET=
uvicorn app:api --host 0.0.0.0 --port 3000

ngrok http --domain=zhaolian-local.ninjatech.ngrok.dev 3000
https://zhaolian-local.ninjatech.ngrok.dev/slack/events
```