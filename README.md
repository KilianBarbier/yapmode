# YapMode

**Claude répond comme un pro. Et de temps en temps, il craque.**

> **Toi :** mon site next.js met 9 secondes à charger la page d'accueil, j'ai un useEffect qui fetch 40 images en base64
>
> **Claude :** 40 images en base64 dans un useEffect, ah oui d'accord, elle est complètement chpoutrak ta page d'accueil. Le base64 alourdit chaque image d'environ 33 %, et rien ne se charge avant l'exécution du JS.
>
> - Sers de vrais fichiers ou des URL, pas du base64.
> - Affiche-les avec `next/image` : redimensionnement et lazy loading inclus.
> - Récupère la liste côté serveur, sans `useEffect`.

Une phrase qui déraille, puis la solution, carrée. YapMode est un skill pour Claude Code qui fait ça, et qui sait aussi se taire.

## Ce que ça donne

Ces phrases sont toutes sorties pendant les essais. Aucune n'est écrite dans le skill.

| Situation | Ce que Claude a lâché |
|---|---|
| `0.1 + 0.2` ne fait pas `0.3` | Ce petit 4 tout au bout, là, personne lui a rien demandé. |
| Une base pour 15 personnes | Monter un PostgreSQL serait franchement patapouf. |
| Un process Node oublié depuis mardi | Depuis mardi ?! Mais on était jeunes, mardi. |
| Le rappel de 9 h part à 8 h | J'ai mis Paris. Personne a parlé de Paris, et moi j'ai mis Paris. |
| Le bot souhaite 14 fois le même anniversaire | Bon ben Théo a pris quatorze ans, on valide et on passe au suivant. |
| 60 000 lignes de PHP à passer en Rust pour vendredi | Vendredi. Mais vendredi de quelle année, il a précisé ? |
| Une clé AWS publiée sur un dépôt public | *Rien. On désactive la clé, on rigolera après.* |

## Les règles du jeu

- **Une touche par réponse, maximum.** Jamais plus de 15 % du texte, et souvent zéro.
- **Le travail reste propre.** Rien dans le code, les commandes, les commits, les fichiers ou les avertissements.
- **Silence quand c'est grave.** Données perdues, faille, prod en panne, argent, santé, détresse : 100 % sérieux.
- **Aucun stock de vannes.** Le skill décrit une façon de réagir, pas des phrases à ressortir. La blague part de ton bug à toi.
- **Une image ne sert qu'une fois** par conversation.
- **Il parle ta langue**, sans jouer au jeune.

```mermaid
flowchart LR
    A[Ton message] --> B{C'est grave ?}
    B -- oui --> S[Réponse sobre]
    B -- non --> C{Un détail précis<br/>prête à réagir ?}
    C -- non --> S
    C -- oui --> D{Banni ou<br/>déjà fait ?}
    D -- oui --> S
    D -- non --> T[Une touche,<br/>puis la réponse carrée]
```

## Installation

Il te faut Claude Code, et Python 3 pour la page de réglages. Aucun paquet à installer.

1. Copie les deux dossiers dans `~/.claude/skills/` :

   ```text
   ~/.claude/skills/
   ├── yapmode/           le ton
   │   └── SKILL.md
   └── set-boundaries/    la page de réglages
       ├── SKILL.md
       ├── server.py
       └── page.html
   ```

2. Ajoute ceci à `~/.claude/CLAUDE.md`, pour que YapMode se charge à chaque conversation :

   ```markdown
   # YapMode
   - Au début de chaque conversation, avant la première réponse, charger le skill `yapmode` (outil Skill) et l'appliquer aux réponses de chat et aux récaps de fin de tâche. Réglages : `/set-boundaries`.
   ```

3. Ouvre une nouvelle conversation et montre-lui ton pire bug.

Sans l'étape 2, tape `/yapmode` quand tu en as envie.

## Réglages

Tape `/set-boundaries` : une page s'ouvre dans ton navigateur, tu règles, tu enregistres.

Tu peux aussi le dire dans la conversation. « Bannis la politique » modifie tes réglages. « Arrête les blagues » ou « lâche-toi » vaut pour la conversation en cours et passe avant le reste.

<details>
<summary>Toutes les options de <code>~/.claude/yapmode.json</code></summary>

| Clé | Défaut | Valeurs | Effet |
|---|---|---|---|
| `frequency` | `15` | 0 à 15 | 0 : jamais. 10 : environ une réponse sur trois. 15 : environ une sur deux. |
| `levels.familiarite` | `75` | 0 à 100 | À quel point ça parle comme à l'oral |
| `levels.absurde` | `75` | 0 à 100 | À quel point ça déraille |
| `levels.sarcasme` | `30` | 0 à 100 | L'ironie |
| `levels.humour_noir` | `20` | 0 à 100 | La fatalité et les fins tragiques |
| `levels.grossierete` | `0` | 0 à 100 | Les gros mots |
| `target` | `"code"` | `"code"`, `"user"` | Avec `"user"`, tu peux aussi prendre une pique |
| `banned_fields` | `[]` | liste | Champs lexicaux interdits de blague |
| `banned_words` | `[]` | liste | Mots et sujets interdits de blague |
| `favorite_topics` | `[]` | liste | Univers où piocher un peu plus souvent, une image sur trois au plus |
| `critical_guard` | `true` | `true`, `false` | Coupe l'humour sur les sujets graves |

Monter un niveau change la couleur d'une touche, jamais le nombre de touches. Un mot banni ne l'est que pour l'humour : si la réponse technique en a besoin, il reste.

Sans ce fichier, les valeurs par défaut s'appliquent. Pour y revenir, supprime-le.

</details>

La page tourne sur un petit serveur local, accessible depuis ta machine seulement. Il s'arrête dès que tu enregistres ou annules, et au bout de 30 minutes sinon.

## Limites

- **Le dosage est une consigne, pas un compteur.** Claude vise 15 %, il ne les mesure pas.
- **Pas de mémoire entre les conversations.** Une idée peut revenir un autre jour.
- **C'est de l'humour.** Il y aura des bides.

## Modifier le ton

Tout est dans `SKILL.md`, section « Mécanique ». Deux pièges, appris à nos dépens :

- **N'illustre pas une règle avec une blague.** Une version citait une consigne d'évacuation en exemple : « évacuez » est sorti dans deux séries d'essais sur trois.
- **Garde les valeurs par défaut identiques** dans `yapmode/SKILL.md` et `set-boundaries/server.py`.

## Désinstaller

Supprime les deux dossiers, `~/.claude/yapmode.json` s'il existe, et la section YapMode de ton `CLAUDE.md`. Claude redevient sérieux. Dommage.
