from flask import Flask, send_from_directory, jsonify

app = Flask(__name__)

# pelitilan alustaminen 
pelitila = {
    "tilanne": "metsanreuna"
}

# 
# Tätä ei löytynyt materiaaleista, vaikka pakko olla tässä muodossa? kiintoisaa...
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/tilanne')
def tilanne():
    return jsonify(pelitila)

@app.route('/metsa')
def metsa():
    pelitila["tilanne"] = "metsa"
    return jsonify(pelitila)
    

@app.route('/keraa_roskat')
def keraaRoskat():
    pelitila["tilanne"] = "voitto"
    return jsonify(pelitila)


@app.route('/syvemmälle')
def havio():
    pelitila["tilanne"] = "havio"
    return jsonify(pelitila)

@app.route('/aloitus')
def aloita_alusta():
    pelitila["tilanne"] = "metsanreuna"
    return jsonify(pelitila)

@app.route('/tallenna')
def tallenna():
    pelitila["tilanne"] = "tallennettu"
    return jsonify(pelitila)


if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=5000)