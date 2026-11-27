"""Exemple senzill de lectura, modificació i escriptura de dades JSON.

Execució des de l'arrel: python 10_fitxers/exemple_json.py
El resultat es desa a exemple_modificat.json, al costat d'aquest script.
"""

import json
from pathlib import Path


def llegir_json(ruta):
    """Llegeix un fitxer JSON i retorna les dades de Python."""
    with open(ruta, "r", encoding="utf-8") as fitxer:
        return json.load(fitxer)


def desar_json(ruta, dades):
    """Desa les dades en un JSON amb accents i sagnat llegible."""
    with open(ruta, "w", encoding="utf-8") as fitxer:
        json.dump(dades, fitxer, ensure_ascii=False, indent=2)
        fitxer.write("\n")


def main():
    # 1. Llegim el fitxer situat al costat de l'script.
    # Això funciona encara que executem el programa des d'una altra carpeta.
    ruta = Path(__file__).with_name("exemple.json")
    dades = llegir_json(ruta)

    # 2. Accedim als camps com en qualsevol diccionari.
    # JSON: objecte -> dict, array -> list, true -> True, null -> None.
    print("Dispositiu:", dades["dispositiu"])
    print("Actiu:", dades["actiu"])
    print("Període (segons):", dades["periode_s"])
    print("Observacions:", dades["observacions"])

    print("\nLectures inicials:")
    for lectura in dades["lectures"]:
        print(lectura["sensor"], lectura["valor"], lectura["unitat"])

    # 3. Modifiquem un camp i afegim un diccionari a la llista de lectures.
    dades["periode_s"] = 10
    dades["observacions"] = "S'ha afegit una lectura de temperatura."
    nova_lectura = {"sensor": "T1", "valor": 22.0, "unitat": "°C"}
    dades["lectures"].append(nova_lectura)

    # 4. Desem en un altre fitxer per conservar les dades inicials.
    ruta_sortida = ruta.with_name("exemple_modificat.json")
    desar_json(ruta_sortida, dades)

    # 5. Tornem a llegir el resultat per comprovar que s'ha desat.
    dades_desades = llegir_json(ruta_sortida)
    print("\nPeríode desat (segons):", dades_desades["periode_s"])
    print("Nombre de lectures desades:", len(dades_desades["lectures"]))
    print("Fitxer desat:", ruta_sortida)


if __name__ == "__main__":
    main()
