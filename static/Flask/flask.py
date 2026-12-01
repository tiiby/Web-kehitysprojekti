from flask import Flask, request
import json

app = Flask(__name__, static_folder=".", static_url_path="")

tallennustiedosto = "save.json"

#app = Flask(__name__)
#@app.route('/')

@app.route('/login')

@app.route('/metsa')

@app.route('/voitto')

@app.route('/havio')

def():


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000, use_reloader=True)
