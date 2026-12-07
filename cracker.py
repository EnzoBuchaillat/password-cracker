import hashlib

def hash_text(texte, hash_length):

    algos_by_length = {
        32: hashlib.md5,
        40: hashlib.sha1,
        64: hashlib.sha256,
        128: hashlib.sha512,
    }

    data = texte.encode()
    return algos_by_length.get(hash_length)(data).hexdigest()

password = "password"

target_hash = hash_text(password, 128)

with open('wordlist.txt', encoding="latin-1") as wordlist:
    for candidate in wordlist :
        candidate_hash = hash_text(candidate.strip(), len(target_hash))
        if candidate_hash == target_hash:
            print(f'mot de passe trouvé : {candidate}')
            break
    else:
        print('Mot de passe non trouvé')