meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o embarazoso",
            "LOL": "Una respuesta común a algo gracioso",
            "Pirarse": "Irse de un sitio o alguien que esta loco, depende del contexto",
            "Chulo": "Bonito o arrogante depende del contexto",
            "Guay": "Algo es genial o estupendo",
            "Por la cara": "Algo que es estraño o sorprendente"
            }

print(meme_dict)
print (input("enter"))
word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")


if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print({word}, "significa", {meme_dict[word]})
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("No se encontro esa palabra")
