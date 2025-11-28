import time
import random
import hashlib

# --- 1. La Cible : Une fonction de hachage simplifiée (volontairement faible) ---
# Pour simuler la "cible" à détruire, nous utilisons une fonction de hachage
# standard (SHA-256) mais nous ne conservons que les 4 premiers caractères
# du hachage. Cela réduit considérablement l'espace de sortie, rendant
# les collisions beaucoup plus probables.
def target_hash_function(data: str) -> str:
    """
    Simule une fonction de hachage faible en tronquant le résultat SHA-256.
    C'est notre "cible" numérique.
    """
    # Utiliser SHA-256 pour le hachage initial
    full_hash = hashlib.sha256(data.encode('utf-8')).hexdigest()
    # Tronquer le hachage pour créer une faiblesse (notre point de résonance)
    return full_hash[:4]

# --- 2. Le Marteau à Oscillation Numérique (MON) ---
def digital_oscillation_hammer(target_hash_func):
    """
    Implémente le MON pour trouver une collision de hachage.
    L'oscillation est la génération de données aléatoires.
    La résonance est la détection d'une collision.
    """
    print("--- Démarrage du Marteau à Oscillation Numérique (MON) ---")
    print(f"Cible : Fonction de hachage tronquée (résultat sur 4 caractères)")
    
    # Dictionnaire pour stocker les hachages déjà trouvés
    # Clé: hachage (résonance), Valeur: donnée d'entrée (oscillation)
    hash_map = {}
    
    # Compteur d'oscillations
    oscillation_count = 0
    
    start_time = time.time()
    
    while True:
        oscillation_count += 1
        
        # --- L'Oscillation : Génération d'une nouvelle donnée d'entrée ---
        # Nous générons une chaîne aléatoire comme "onde" d'attaque.
        random_data = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=10))
        
        # Calcul du hachage (application de l'onde sur la cible)
        current_hash = target_hash_func(random_data)
        
        # --- La Résonance / Destruction ---
        if current_hash in hash_map:
            # Collision trouvée ! C'est la "résonance destructive".
            
            # Donnée 1 (l'ancienne oscillation)
            data1 = hash_map[current_hash]
            # Donnée 2 (la nouvelle oscillation)
            data2 = random_data
            
            # Vérification pour s'assurer que les données sont différentes
            if data1 != data2:
                end_time = time.time()
                
                print("\n" + "="*50)
                print("!!! RÉSONANCE DESTRUCTIVE TROUVÉE !!!")
                print("Collision de hachage détectée. La cible est 'détruite'.")
                print("="*50)
                
                print(f"Nombre d'oscillations : {oscillation_count}")
                print(f"Temps écoulé : {end_time - start_time:.2f} secondes")
                print(f"Hachage (Résonance) : {current_hash}")
                print("-" * 20)
                print(f"Oscillation 1 (Donnée) : '{data1}'")
                print(f"Oscillation 2 (Donnée) : '{data2}'")
                print("-" * 20)
                print(f"Vérification Hachage 1 : {target_hash_func(data1)}")
                print(f"Vérification Hachage 2 : {target_hash_func(data2)}")
                
                return data1, data2, current_hash, oscillation_count
        else:
            # Pas de résonance, on stocke le résultat de l'oscillation
            hash_map[current_hash] = random_data
            
        # Affichage de progression pour les longues recherches
        if oscillation_count % 10000 == 0:
            print(f"Oscillations : {oscillation_count} | Hachages uniques : {len(hash_map)}", end='\r')

# --- Bloc d'exécution ---
if __name__ == "__main__":
    # Lancement du MON sur la fonction cible
    digital_oscillation_hammer(target_hash_function)
