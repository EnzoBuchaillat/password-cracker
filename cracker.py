import hashlib

def hacher(texte):
    encode = texte.encode()
    return hashlib.sha256(encode).hexdigest()

chaine = "password"

hash_cible = hacher(chaine)

with open('wordlist.txt', encoding="latin-1") as f:
    for word in f :
        hash = hacher(word.strip())
        if hash == hash_cible:
            print(f'mot de passe trouvé : {word}')
            break
    else:
        print('Mot de passe non trouvé')






