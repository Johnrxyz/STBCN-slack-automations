import json
import urllib.request
import os

# Webhook URL for #ops-task-management
OTM_WEBHOOK_URL = os.environ.get("OSD_WEBHOOK_URL")

# Every Monday 8PM PHT

blocks_payload = {
    "blocks": [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": "📅 Happy Monday!",
                "emoji": True
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "New week. @all-staff — Please post your *top 3 priorities* for this week in thread by *9:30 AM*."
            }
        },
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": "Let's crush it this week! 💪"
                }
            ]
        }
    ]
}

data = json.dumps(blocks_payload).encode('utf-8')
req = urllib.request.Request(
    OTM_WEBHOOK_URL, 
    data=data, 
    headers={'Content-Type': 'application/json'}
)

try:
    with urllib.request.urlopen(req) as response:
        if response.getcode() == 200:
            print("Successfully posted Monday task check message!")
except Exception as e:
    print(f"Error sending message to Slack: {e}")
