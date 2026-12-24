# Semaine 1 : tokenizer caractère
# Ma prédiction pour encode("chat") :

corpus = "le chat dort"
dic = {}
dic_inversed = {}
# 1. Le vocabulaire : caractère -> identifiant
def dictionnary(corp):
    i = 0
    for c in corp:
        if c not in dic:
            dic[c] = i
            i+=1
        else:
            pass

# 2. Le dictionnaire inverse : identifiant -> caractère
# A ton besoin de construire un dictionnaire à l'envers ?
# une fois au decode je comprends qu'il me faut get_key qui n'existe pas en python
def dictionnary_inversed(dic):
    for k,v in dic.items():
        if v not in dic_inversed:
            dic_inversed[v] = k
        else:
            pass

# 3. Du texte vers les identifiants
def encode(prompt):
    encoded_prompt = []
    for c in prompt:
        if c in dic:
            encoded_prompt.append(dic[c])
        else:
            encoded_prompt.append(-1)
    return encoded_prompt



# 4. Des identifiants vers le texte
def decode(ids):
    decoded_prompt = ""
    for id in ids:
        if id in dic_inversed:
            decoded_prompt += dic_inversed[id]
        else:
            decoded_prompt += "?"
    return decoded_prompt



# 5. Vérification
if __name__ == "__main__":
    dictionnary(corpus)
    print(len(dic))
    dictionnary_inversed(dic)
    print(dic)
    ids = encode("chat")
    print("encode \"tach\" :", encode("tach"))
    print("decode \"tach\" :", decode(encode("tach")))
    print("encode \"Chat\" :", encode("Chat"))
    print("decode \"Chat\" :", decode(encode("Chat")))
    print("encode :", ids)
    print(len(dic))
    print("decode :", decode(ids))
    print("aller-retour réussi :", decode(encode(corpus)) == corpus)
