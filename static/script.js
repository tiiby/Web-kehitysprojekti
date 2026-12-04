"use strict";

async function kirjautuminen(tehty) {
    tehty.preventDefault();
    const pelaajanIka = parseInt(ika.value);
    if (pelaajanIka >= 12) {
        document.querySelector("#kirjautuminen").innerHTML = `<p>Hei, ${nimi.value}! Tervetuloa pelaamaan!</p>`;
        const tila = await tilanne();
        paivitaNakyma(tila);
    } else {
        document.querySelector("#kirjautuminen").innerHTML = `<p>Olet liian nuori pelaamaan. :(</p>`;
        return;
    }
}

async function tilanne() {
    const response = await fetch("/tilanne");
    const tila =  await response.json();
    return tila;
}

function paivitaNakyma(tila) {
    const pelinakyma = document.querySelector("#pelinakyma");
    const ohjeteksti = document.querySelector("#ohjeteksti");
    const toiminnot = document.querySelector("#toiminnot");
    if (tila.tilanne === "metsanreuna") {
        pelinakyma.src = "https://via.placeholder.com/800x480";
        ohjeteksti.innerHTML = "<p>Olet saapunut metsän reunaan. Kerää roskat, mutta varo karhua!</p>";
        toiminnot.innerHTML =
        `<button id="metsa" class="valintanappi">Mene metsään</button>
        <button id="tallenna" class="valintanappi">Tallenna</button>`;
        const metsanappi = document.querySelector("#metsa");
        metsanappi.addEventListener("click", metsa);
        /*const tallennanappi = document.querySelector("#tallenna");
        tallennanappi.addEventListener("click", tallenna);*/

    } else if (tila.tilanne === "metsa") {
        pelinakyma.src = "https://via.placeholder.com/800x480";
        ohjeteksti.innerHTML = `<p>Olet metsässä. Mitä haluat tehdä ${nimi.value}?</p>`;
        toiminnot.innerHTML =
        `<button id="meneSyvemmalle" class="valintanappi">Mene syvemmälle metsään</button>
        <button id= "keraaRoskia" class="valintanappi">Kerää roskia</button>
        <button id="tallenna" class="valintanappi">Tallenna</button>`;
        const syvemmalle = document.querySelector("#meneSyvemmalle");
        syvemmalle.addEventListener("click", havio);
        /*const tallennanappi = document.querySelector("#tallenna");
        tallennanappi.addEventListener("click", tallenna);*/
        const roskankerays = document.querySelector("#keraaRoskia");
        roskankerays.addEventListener("click", voitto);

    } else if (tila.tilanne === "voitto") {
        pelinakyma.src = "https://via.placeholder.com/800x480";
        ohjeteksti.innerHTML = `<p>Onneksi olkoon ${nimi.value}! Voitit pelin!</p>`;
        toiminnot.innerHTML = `<button id="aloitaAlusta" class="valintanappi">Aloita alusta</button>`;
        const aloitus = document.querySelector("#aloitaAlusta");
        aloitus.addEventListener("click", aloitaAlusta);

    } else if (tila.tilanne === "havio") {
        pelinakyma.src = "https://via.placeholder.com/800x480";
        ohjeteksti.innerHTML = `<p>Voi ei ${nimi.value}! Karhu söi sinut!</p>`;
        toiminnot.innerHTML = `<button id="aloitaAlusta" class="valintanappi">Aloita alusta</button>`;
        const aloitus = document.querySelector("#aloitaAlusta");
        aloitus.addEventListener("click", aloitaAlusta);
    } else if (tila.tilanne === "tallennettu") {
        pelinakyma.src = //etusivu
        ohjeteksti.innerHTML = `<p>Olet saapunut metsän reunaan. Kerää roskat, mutta varo karhua!</p>
                                <p>Tallennettu!</p>`;
        toiminnot.innerHTML =
        `<button id="metsa" class="valintanappi">Mene metsään</button>
        <button id="tallenna" class="valintanappi">Tallenna</button>`;
        const metsanappi = document.querySelector("#metsa");
        metsanappi.addEventListener("click", metsa);
        /*const tallennanappi = document.querySelector("#tallenna");
        tallennanappi.addEventListener("click", tallenna);*/

    }
}

async function metsa() {
    const response = await fetch("/metsa");
    const tila = await response.json();
    paivitaNakyma(tila);
}

async function voitto() {
    const response = await fetch("/keraa_roskat");
    const tila = await response.json();
    paivitaNakyma(tila);
}

async function havio() {
    const response = await fetch("/syvemmalle");
    const tila = await response.json();
    paivitaNakyma(tila);    
}

async function aloitaAlusta() {
    const response = await fetch("/aloitus");
    const tila = await response.json();
    paivitaNakyma(tila);
}

let nimi = document.querySelector("#nimi");
let ika = document.querySelector("#ika");
const form = document.querySelector("form");
form.addEventListener("submit", kirjautuminen);
