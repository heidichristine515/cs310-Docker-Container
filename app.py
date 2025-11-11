from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '<h1>Hello, World!</h1><p>This is a simple Flask app running in Docker!</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
