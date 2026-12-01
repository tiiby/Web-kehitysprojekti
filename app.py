from flask import Flask, send_from_directory, jsonify, request
import os
import json

app = Flask(__name__)

@app.route('/static/<path:filename>')
def serve_static(filename):
    return send_from_directory('static', filename)

@app.route('/login')
def login():
    try: 
        kansio = os.path.dirname(__file__)
        polku = os.path.join(kansio, tallennustiedosto)
        with open(polku, "r", encoding="utf-8") as tiedosto:
            data = json.load(tiedosto)
    except FileNotFoundError:
        data = {}
    return data

@app.route('/metsa')
def metsa():
    

@app.route('/voitto')
def voitto():



@app.route('/havio')
def havio():

if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=5000)