# Marteau à Oscillation Numérique (MON) / Digital Oscillation Hammer (DOH)

## 🇫🇷 Français

Ce projet est une simulation conceptuelle d'un **Marteau à Oscillation Numérique (MON)**, explorant une idée d'innovation dans le domaine de la cybersécurité et de l'analyse algorithmique.

Le MON est conçu pour provoquer une **"résonance destructive"** dans une cible numérique (ici, une fonction de hachage faible) afin d'en révéler les vulnérabilités.

### Le Concept

| Composant du MON | Description Numérique | Rôle dans l'Innovation |
| :--- | :--- | :--- |
| **L'Oscillation** | Génération rapide de données d'entrée aléatoires. | Simule l'envoi d'une "onde" d'attaque. |
| **La Cible** | Une fonction de hachage SHA-256 tronquée à 4 caractères. | Représente un algorithme critique à tester. |
| **La Résonance** | Détection d'une **collision de hachage** (deux entrées différentes donnent le même hachage). | Preuve de la vulnérabilité de l'algorithme. |
| **La Destruction** | La perte de l'unicité de la fonction de hachage. | Démontre la faille de sécurité. |

### Exécution

Le script a trouvé une collision en seulement 448 oscillations, prouvant la faiblesse de la fonction cible.

```bash
python3 digital_oscillation_hammer.py
```

## 🇬🇧 English

This project is a conceptual simulation of a **Digital Oscillation Hammer (DOH)**, exploring an innovative idea in the field of cybersecurity and algorithmic analysis.

The DOH is designed to provoke a **"destructive resonance"** in a digital target (here, a weak hashing function) to reveal its vulnerabilities.

### The Concept

| DOH Component | Digital Description | Role in Innovation |
| :--- | :--- | :--- |
| **The Oscillation** | Rapid generation of random input data. | Simulates sending an attack "wave". |
| **The Target** | A SHA-256 hashing function truncated to 4 characters. | Represents a critical algorithm to be tested. |
| **The Resonance** | Detection of a **hash collision** (two different inputs yield the same hash). | Proof of the algorithm's vulnerability. |
| **The Destruction** | The loss of the hashing function's uniqueness. | Demonstrates the security flaw. |

### Execution

The script found a collision in just 448 oscillations, proving the weakness of the target function.

```bash
python3 digital_oscillation_hammer.py
```
