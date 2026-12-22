---
name: set-boundaries
description: Ouvre dans le navigateur la page de réglages de YapMode (fréquence, familiarité, absurde, sarcasme, humour noir, grossièreté, champs lexicaux et mots bannis, sujets de prédilection, garde-fou). À utiliser quand l'utilisateur tape /set-boundaries ou veut régler l'humour de Claude, bannir un mot ou un sujet des blagues, ou changer ses limites.
---

# Réglages de YapMode

1. Lancer `server.py`, situé dans le dossier de ce skill, **en arrière-plan** : `py "<dossier du skill>/server.py"` sous Windows, `python3` ailleurs. Le script ouvre la page dans le navigateur et affiche son adresse.
2. Dire à l'utilisateur en une phrase que la page est ouverte, avec l'adresse au cas où elle ne s'affiche pas. Puis terminer le tour, sans surveiller le script.
3. Le script s'arrête seul. Sa dernière ligne donne le résultat :
   - `saved` : relire `~/.claude/yapmode.json`, appliquer les réglages dès la réponse suivante et le confirmer en une phrase ;
   - `cancelled` ou `timeout` (30 minutes sans enregistrement) : rien n'a changé, le dire en une phrase.

Si l'utilisateur demande un changement précis dans le chat (« bannis la politique »), modifier directement `~/.claude/yapmode.json` sans ouvrir la page, en gardant les autres clés. Les clés et valeurs admises sont dans `DEFAULTS` et `clean()` de `server.py`.

Ne pas lire `page.html` : ses phrases d'aperçu servent à l'utilisateur et finiraient recopiées dans les réponses.
