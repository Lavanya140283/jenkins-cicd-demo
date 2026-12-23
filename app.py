from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Version 1.0 - Deployed via Jenkins Webhook!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
