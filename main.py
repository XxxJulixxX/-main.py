meme_dict = {
    "LOL": "Una respuesta común a algo gracioso",
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "ROFL": "Una respuesta a una broma",
    "SHEESH": "Ligera desaprobación",
    "CREEPY": "Aterrador, siniestro",
    "AGGRO": "Ponerse agresivo o enojado"
}

print("¡Bienvenido al diccionario de memes!")
print("Escribe las palabras en MAYÚSCULAS.")

for i in range(5):
    word = input("Escribe una palabra: ")

    if word in meme_dict:
        print(meme_dict[word])
    else:
        print("Lo siento, esa palabra no está en el diccionario.")
