import datetime
import json
import urllib.request
import os

AS_WEBHOOK_URL = os.environ.get("OSD_WEBHOOK_URL")

# Everyday 8PM PHT

current_day = datetime.datetime.now().strftime("%A")
blocks_payload = {
    "blocks": [
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"Good morning! Happy {current_day} :tada:\n\nDont forget to vote for *ST BUSINESS CONSULTING NETWORK* today!\nhttps://tinyurl.com/ypvbhrdz"
            }
        },
        {
            "type": "divider"
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "*Voted today?*\n_Please react below!_"
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "✅ *Voted!*\n🙂 *Doing it now*"
            }
        }
    ]
}

data = json.dumps(blocks_payload).encode('utf-8')
req = urllib.request.Request(
    AS_WEBHOOK_URL, 
    data=data, 
    headers={'Content-Type': 'application/json'}
)

try:
    with urllib.request.urlopen(req) as response:
        if response.getcode() == 200:
            print(f"Successfully posted daily poll for {current_day}!")
except Exception as e:
    print(f"Error sending message to Slack: {e}")
