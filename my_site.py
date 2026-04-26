from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Мой сервер работает!<h1><p>Это первая страница сайта.</p>"

if __name__ == '__main':
    app.run(debug=True, port=5000)
