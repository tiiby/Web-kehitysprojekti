from flask import Flask, request
import json
import save.json
import os

app = Flask(__name__, static_folder=".", static_url_path="")

tallennustiedosto = "save.json"

#@app.route('/')
@app.route('/login')
def login():
    arg = request.args
    try: 
        kansio = os.path.dirname(__file__)
        polku = os.path.join(kansio, save.json)
        with open(polku, "r", encoding="utf-8") as tiedosto:
            data = json.load(tiedosto)
    except FileNotFoundError:
        data = {}
    return data

@app.route('/metsa')
def metsa():
    arg = request.args

@app.route('/voitto')
def voitto():
    arg = request.args

@app.route('/havio')
def havio():
    arg = request.args

    return response
    

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3000, use_reloader=True)
