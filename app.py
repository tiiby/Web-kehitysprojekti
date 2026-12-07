from flask import Flask, send_from_directory, jsonify, request
import json

app = Flask(__name__)

# Pelitilan alustaminen 
pelitila = {
    "tilanne": "metsanreuna"
}

# Tätä ei löytynyt materiaaleista, vaikka pakko olla tässä muodossa? kiintoisaa...
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

# Lähettää aloitustilanteen JavaScriptille kirjautumisen ja iän tarkistuksen jälkeen
@app.route('/tilanne')
def tilanne():
    return jsonify(pelitila)

# Pelin aloitus palautus
@app.route('/metsa')
def metsa():
    pelitila["tilanne"] = "metsa"
    return jsonify(pelitila)
    
# Voittotilanteen palautus
@app.route('/keraa_roskat')
def keraaRoskat():
    pelitila["tilanne"] = "voitto"
    return jsonify(pelitila)

# Häviötilanteen palautus
@app.route('/syvemmalle')
def havio():
    pelitila["tilanne"] = "havio"
    return jsonify(pelitila)

# Voiton tai häviön jälkeen voidaan aloittaa peli alusta
@app.route('/aloitus')
def aloita_alusta():
    pelitila["tilanne"] = "metsanreuna"
    return jsonify(pelitila)

# Pelaajan nimen, iän ja pelitilanteen tallennus JSON-tiedostoon
@app.route('/tallenna')
def tallenna():
    args = request.args

    nimi = args.get("nimi")
    ika = args.get("ika")

    pelaajan_data = {
        "pelaajan_nimi": nimi,
        "pelaajan_ika": ika,
        "pelitilanne": pelitila["tilanne"]
    }
    with open("static/save.json", "w") as tiedosto:
        json.dump(pelaajan_data, tiedosto)

    return jsonify(pelitila)


if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=5000)