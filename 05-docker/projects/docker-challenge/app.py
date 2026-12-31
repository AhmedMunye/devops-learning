from flask import Flask
import redis
import os

app = Flask(__name__)
redis_host = os.getenv('REDIS_HOST', 'redis')
redis_port = int(os.getenv('REDIS_PORT', '6379'))
cache = redis.Redis(host=redis_host, port=redis_port)

@app.route('/')
def home():
    return "<h1>Welcome to my simple Python Flask web application!</h1>"

@app.route('/count')
def hello():
    counter = cache.incr('hits')
    return f"<h1>This webpage has been viewed {counter} time(s)</h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002, debug=True)