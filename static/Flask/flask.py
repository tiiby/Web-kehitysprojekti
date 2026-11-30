from flask import Flask, request
import json

<<<<<<< HEAD
import os

=======
app = Flask(__name__, static_folder=".", static_url_path="")

tallennustiedosto = "save.json"




if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)
>>>>>>> b75b4edf78a553b2ea14a196a98f3c4e8c60236a
