import datetime
import json
import urllib.request
import os

#all-stbcn
AS_WEBHOOK_URL = os.environ.get("AS_WEBHOOK_URL")

# Every Wednesday 8PM PHT

# You can adjust this to dynamically pull the time from the event if needed
MEETING_TIME = "1:00 AM"

# agenda_text = get_meeting_agenda()
agenda_text = "_Please review your weekly tasks and be prepared to discuss priorities._"

blocks_payload = {
    "blocks": [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": "📢 Team Meeting Reminder",
                "emoji": True
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*Wednesday team meeting tomorrow at {MEETING_TIME}!*"
            }
        },
        {
            "type": "divider"
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*Agenda:*\n{agenda_text}"
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "Please confirm your attendance with a reaction emoji below. :white_check_mark: for yes, :x: for no."
            }
        },
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": "Looking forward to seeing everyone! 🚀"
                }
            ]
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
            print("Successfully posted meeting reminder!")
except Exception as e:
    print(f"Error sending message to Slack: {e}")