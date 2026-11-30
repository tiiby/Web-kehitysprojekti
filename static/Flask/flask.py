from flask import Flask, request
import json

app = Flask(__name__, static_folder=".", static_url_path="")

tallennustiedosto = "save.json"


JOOOO

if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)
