import datetime
import json
import urllib.request
import os

# Webhook URL for #ops-daily-standup
OSD_WEBHOOK_URL = os.environ.get("OSD_WEBHOOK_URL")

# Everyday 8PM PHT

current_day = datetime.datetime.now().strftime("%A")

blocks_payload = {
    "blocks": [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": f"Daily Standup - {current_day} ☕",
                "emoji": True
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "Good morning @all-staff! Time for your daily standup. Please *reply in thread* below :thread:"
            }
        },
        {
            "type": "divider"
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": ":one: *What did you accomplish yesterday?*\n:two: *What are you working on today?*\n:three: *Any blockers?*"
            }
        },
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": "_Communication is key to our success! Let's get those updates in._ 🚀"
                }
            ]
        }
    ]
}

data = json.dumps(blocks_payload).encode('utf-8')
req = urllib.request.Request(
    OSD_WEBHOOK_URL, 
    data=data, 
    headers={'Content-Type': 'application/json'}
)

try:
    with urllib.request.urlopen(req) as response:
        if response.getcode() == 200:
            print("Successfully posted daily standup message!")
except Exception as e:
    print(f"Error sending message to Slack: {e}")