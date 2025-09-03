import redis
import requests
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

SLACK_BOT_TOKEN = "xoxb-your-slack-bot-token"
SLACK_APP_TOKEN = "xapp-your-slack-app-level-token"
MCP_SERVER = "http://127.0.0.1:5000"

app = App(token=SLACK_BOT_TOKEN)
r = redis.Redis(host='localhost', port=6379, db=0)

@app.event("app_mention")
def handle_mentions(body, say):
    user = body['event']['user']
    text = body['event']['text']
    if text.startswith("search"):
        query = text.split(" ", 1)[1]
        resp = requests.post(f"{MCP_SERVER}/searchDocs", json={"query": query})
        results = resp.json()
        if results:
            r.set(user, str([res['title'] for res in results]))
            msg = "\n".join([f"{i+1}. {res['title']}" for i, res in enumerate(results)])
            say(f"Search results:\n{msg}")
        else:
            say("No results found.")
    elif text.startswith("get"):
        try:
            index = int(text.split(" ", 1)[1]) - 1
            files = eval(r.get(user).decode())
            filename = files[index]
            resp = requests.post(f"{MCP_SERVER}/getDocContent", json={"filename": filename})
            content = resp.json().get("content", "Not found")
            say(f"Content of {filename}:\n{content}")
        except Exception as e:
            say(f"Error: {str(e)}")

if __name__ == "__main__":
    SocketModeHandler(app, SLACK_APP_TOKEN).start()
