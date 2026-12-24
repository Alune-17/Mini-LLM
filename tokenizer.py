# Semaine 1 : tokenizer caractère
# Ma prédiction pour encode("chat") :

corpus = "le chat dort"

# 1. Le vocabulaire : caractère -> identifiant


# 2. Le dictionnaire inverse : identifiant -> caractère


# 3. Du texte vers les identifiants
def encode(prompt):
    pass


# 4. Des identifiants vers le texte
def decode(ids):
    pass


# 5. Vérification
if __name__ == "__main__":
    ids = encode("chat")
    print("encode :", ids)
    print("decode :", decode(ids))
    print("aller-retour réussi :", decode(encode(corpus)) == corpus)
