# Password Cracker (Python)

> ⚠️ **Projet en cours.** L'attaque par dictionnaire fonctionne. La force brute et la protection par sel (bcrypt) arrivent — voir la [roadmap](#roadmap).

Un outil éducatif, écrit en Python, pour comprendre **comment on casse un mot de passe à partir de son empreinte (hash)**, et surtout **comment on s'en protège**.

Ce projet m'a servi à apprendre Python et à mettre en pratique des notions de cryptographie (fonctions de hachage).

## Comment ça marche

Une fonction de hachage transforme un mot de passe en une empreinte de taille fixe. C'est **à sens unique** : on ne peut pas revenir du hash au mot de passe. La seule façon de « retrouver » un mot de passe, c'est de **deviner** : on hache des candidats et on compare au hash cible.

L'outil **détecte automatiquement l'algorithme** à partir de la longueur du hash cible (32 → MD5, 40 → SHA-1, 64 → SHA-256, 128 → SHA-512), puis hache chaque candidat avec le bon algorithme avant de comparer.

| Attaque | Principe | État |
| --- | --- | --- |
| **Dictionnaire** | Tester une liste de mots de passe courants ou déjà fuités | ✅ Fait |
| **Force brute** | Générer et tester toutes les combinaisons de caractères | 🔜 À venir |

## Fonctionnalités actuelles

- Support de **plusieurs algorithmes** : MD5, SHA-1, SHA-256, SHA-512
- **Détection automatique** de l'algorithme selon la longueur du hash cible
- **Attaque par dictionnaire** à partir d'un fichier texte (une entrée par ligne)
- Compatible avec les grosses wordlists (lecture en `latin-1` pour éviter les erreurs d'encodage)
- Message clair selon que le mot de passe est trouvé ou non

## Utilisation

Requis : Python 3.

```bash
python3 cracker.py
```

Le programme demande :
1. le **hash cible** à casser,
2. le **nom du fichier wordlist** à utiliser (ex. `wordlist.txt` ou `rockyou.txt`).

Il déduit automatiquement l'algorithme à partir de la longueur du hash, puis teste chaque mot de la liste jusqu'à trouver une correspondance (ou épuiser la liste).

Pour générer un hash de test, tu peux utiliser l'outil compagnon [hash-password](https://github.com/EnzoBuchaillat/hash-password).

Un petit fichier `wordlist.txt` est fourni comme exemple. Pour tester sur une vraie wordlist (par exemple `rockyou.txt`), télécharge-la de ton côté : elle n'est pas incluse dans ce dépôt (trop lourde, et c'est une liste de mots de passe réels issus de fuites).

## Roadmap

- [x] Hachage (MD5, SHA-1, SHA-256, SHA-512)
- [x] Détection automatique de l'algorithme selon la longueur du hash
- [x] Attaque par dictionnaire depuis un fichier
- [ ] Attaque par force brute (génération des combinaisons avec `itertools`)
- [ ] Mesure et comparaison des temps d'attaque selon la longueur et l'alphabet
- [ ] Démonstration de la **défense** : sel (salt) et hachage lent avec **bcrypt**

## Note légale

Projet **éducatif**. À utiliser **uniquement sur des empreintes que vous générez vous-même** ou dans un environnement d'entraînement prévu pour ça. Tenter de casser le mot de passe d'autrui sans autorisation est illégal.

## Auteur

Enzo Buchaillat — étudiant en BUT Informatique, en apprentissage de la cybersécurité.