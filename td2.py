print("=" * 70)
print("TD2 - Chiffrement de César")
print("=" * 70)

def caesar_cipher(message, shift):
    """
    Chiffre un message avec le chiffrement de César
    shift: décalage (positif pour chiffrer, négatif pour déchiffrer)
    """
    result = ""
    
    for c in message:
        if c.isupper():  # Lettres majuscules (A-Z)
            result += chr((ord(c) - 65 + shift) % 26 + 65)
        elif c.islower():  # Lettres minuscules (a-z)
            result += chr((ord(c) - 97 + shift) % 26 + 97)
        elif c.isdigit():  # Chiffres (0-9)
            result += chr((ord(c) - 48 + shift) % 10 + 48)
        else:  # Autres caractères (espace, ponctuation, etc.)
            result += c
    
    return result

def caesar_decrypt(cipher, shift):
    """Déchiffre un message chiffré avec César (décalage négatif)"""
    return caesar_cipher(cipher, -shift)

# ============================================
# TEST 1: LETTRES MINUSCULES
# ============================================
print("\n" + "-" * 50)
print("TEST 1: Lettres minuscules")
print("-" * 50)

message1 = "bonjour"
shift1 = 3
cipher1 = caesar_cipher(message1, shift1)
decipher1 = caesar_decrypt(cipher1, shift1)

print(f"Message original : {message1}")
print(f"Décalage         : {shift1}")
print(f"Message chiffré  : {cipher1}")
print(f"Message déchiffré: {decipher1}")
print(f"✅ Vérification  : {'RÉUSSI' if message1 == decipher1 else 'ÉCHEC'}")

# ============================================
# TEST 2: LETTRES MAJUSCULES
# ============================================
print("\n" + "-" * 50)
print("TEST 2: Lettres majuscules")
print("-" * 50)

message2 = "HELLO"
shift2 = 5
cipher2 = caesar_cipher(message2, shift2)
decipher2 = caesar_decrypt(cipher2, shift2)

print(f"Message original : {message2}")
print(f"Décalage         : {shift2}")
print(f"Message chiffré  : {cipher2}")
print(f"Message déchiffré: {decipher2}")
print(f"✅ Vérification  : {'RÉUSSI' if message2 == decipher2 else 'ÉCHEC'}")

# ============================================
# TEST 3: CHIFFRES UNIQUEMENT
# ============================================
print("\n" + "-" * 50)
print("TEST 3: Chiffres uniquement")
print("-" * 50)

message3 = "1234567890"
shift3 = 4
cipher3 = caesar_cipher(message3, shift3)
decipher3 = caesar_decrypt(cipher3, shift3)

print(f"Message original : {message3}")
print(f"Décalage         : {shift3}")
print(f"Message chiffré  : {cipher3}")
print(f"Message déchiffré: {decipher3}")
print(f"✅ Vérification  : {'RÉUSSI' if message3 == decipher3 else 'ÉCHEC'}")

# ============================================
# TEST 4: MELANGE (Maj + Min + Chiffres)
# ============================================
print("\n" + "-" * 50)
print("TEST 4: Mélange (Maj + Min + Chiffres)")
print("-" * 50)

message4 = "Bonjour123"
shift4 = 7
cipher4 = caesar_cipher(message4, shift4)
decipher4 = caesar_decrypt(cipher4, shift4)

print(f"Message original : {message4}")
print(f"Décalage         : {shift4}")
print(f"Message chiffré  : {cipher4}")
print(f"Message déchiffré: {decipher4}")
print(f"✅ Vérification  : {'RÉUSSI' if message4 == decipher4 else 'ÉCHEC'}")

# ============================================
# TEST 5: AVEC ESPACES ET PONCTUATION
# ============================================
print("\n" + "-" * 50)
print("TEST 5: Avec espaces et ponctuation")
print("-" * 50)

message5 = "Hello World! 123"
shift5 = 3
cipher5 = caesar_cipher(message5, shift5)
decipher5 = caesar_decrypt(cipher5, shift5)

print(f"Message original : {message5}")
print(f"Décalage         : {shift5}")
print(f"Message chiffré  : {cipher5}")
print(f"Message déchiffré: {decipher5}")
print(f"✅ Vérification  : {'RÉUSSI' if message5 == decipher5 else 'ÉCHEC'}")

# ============================================
# ANALYSE FINALE
# ============================================
print("\n" + "=" * 70)
print("ANALYSE DU CHIFFREMENT CÉSAR")
print("=" * 70)

print("\n1. Comment ça fonctionne?")
print("   • Chaque lettre est décalée d'un nombre fixe 'k' dans l'alphabet")
print("   • Formule: C = (P + k) mod 26 (pour les lettres)")
print("   • Formule: C = (P + k) mod 10 (pour les chiffres)")

print("\n2. Forces et faiblesses:")
print("   ✅ Avantage: Très simple à implémenter")
print("   ❌ Faiblesse: Seulement 26 possibilités pour l'alphabet anglais")
print("   ❌ Faiblesse: Attaque par force brute très facile")
print("   ❌ Faiblesse: Analyse fréquentielle peut casser le code")

print("\n3. Pour les chiffres:")
print("   • Les chiffres 0-9 tournent aussi en boucle")
print("   • Exemple: '9' + décalage 2 → '1' (car 9 → 0 → 1)")

print("\n4. Résumé des tests:")
print("   ✅ Lettres minuscules: OK")
print("   ✅ Lettres majuscules: OK")
print("   ✅ Chiffres: OK")
print("   ✅ Mélange: OK")
print("   ✅ Espaces et ponctuation: conservés sans modification")
