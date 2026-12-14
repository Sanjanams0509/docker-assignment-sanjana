from flask import Flask
import redis
import os

app = Flask(__name__)

redis_host = os.getenv("REDIS_HOST", "redis")
r = redis.Redis(host=redis_host, port=6379, decode_responses=True)


@app.route("/")
def home():
    count = r.incr("visits")
    return f"""
    <h1>Docker Compose Visit Counter</h1>
    <h2>Visits: {count}</h2>
    <p>Refresh the page and the count will increase.</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
