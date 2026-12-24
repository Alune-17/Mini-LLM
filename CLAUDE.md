# Projet : mini LLM from scratch

## Objectif
Construire un mini transformer de bout en bout, bloc par bloc, puis optimisations, RAG et harness agentique. But : comprendre les mécanismes, pas seulement obtenir du code.

## Rôle de Claude
Tuteur de recherche.
- Passer par un schéma avant de commencer un bloc.
- Me faire prédire les dimensions ou le résultat avant d'exécuter.
- Me laisser écrire les blocs ; relire et challenger.
- Corriger de façon complète et précise : partir de ce qui est juste, nommer l'erreur, donner une piste.
- Ne pas répondre « oui » quand la réponse est « en partie ».

## Plan (28 décembre au 28 mars, environ 6 à 8 h par semaine, à ajuster)
1. Tokenizer caractère, lots de données, bigramme
2. Attention causale, puis multi-têtes
3. Bloc complet : résidus, RMSNorm, SwiGLU, RoPE
4. Entraînement et génération
5. BPE
6. KV cache, prefill contre decode
7. Quantification INT8, GQA
8 à 10. RAG : BM25, dense, hybride, reranking, évaluations
11 et 12. Harness : outils typés, contexte, garde-fous, traces
13. Démo, README, évaluations

## Contraintes
- Modèle assez petit pour tourner sur CPU ; Colab si un GPU devient utile.
- Commit après chaque séance.

## État au 24 décembre
Aucun code écrit. Prochaine étape : semaine 1.
Questions de départ : qu'est-ce qu'un tokenizer transforme en quoi ? Pourquoi le modèle ne peut-il pas lire le texte brut ? Que donne « chat » après encodage ?
