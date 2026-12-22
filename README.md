<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banniere-dark.png">
  <img src="docs/banniere-light.png" alt="YapMode. Claude répond comme un pro. Et de temps en temps, il craque." width="100%">
</picture>

<br><br>

[![Claude Code](https://img.shields.io/badge/Claude_Code-skill-1d1d20)](https://code.claude.com/docs/en/skills)
[![Python 3](https://img.shields.io/badge/Python-3-1d1d20)](https://www.python.org/)
[![Dépendances : zéro](https://img.shields.io/badge/d%C3%A9pendances-z%C3%A9ro-1d1d20)](#installation)
[![Licence MIT](https://img.shields.io/badge/licence-MIT-ffe3a0)](LICENSE)

**[Exemples](#ce-que-ça-donne)** &nbsp;|&nbsp; **[Installation](#installation)** &nbsp;|&nbsp; **[Réglages](#réglages)** &nbsp;|&nbsp; **[Fonctionnement](#comment-ça-marche)** &nbsp;|&nbsp; **[Questions](#questions)**

</div>

YapMode est un skill pour [Claude Code](https://code.claude.com/docs). Il laisse Claude lâcher **une** phrase absurde quand ton bug le mérite, puis donner la solution comme si de rien n'était. Quand c'est grave, il se tait.

## Ce que ça donne

Des vraies réponses, sorties pendant les essais. Aucune n'est écrite dans le skill.

| Tu dis que… | Claude lâche |
|:--|:--|
| `0.1 + 0.2` ne fait pas `0.3` | « Ce petit 4 tout au bout, là, personne lui a rien demandé. » |
| tu hésites sur la base, pour 15 personnes | « Monter un PostgreSQL serait franchement patapouf. » |
| un process Node traîne depuis mardi | « Depuis mardi ?! Mais on était jeunes, mardi. » |
| ton rappel de 9 h part à 8 h | « J'ai mis Paris. Personne a parlé de Paris, et moi j'ai mis Paris. » |
| 60 000 lignes de PHP passent en Rust pour vendredi | « Vendredi. Mais vendredi de quelle année, il a précisé ? » |

Et quand tu as poussé ta clé AWS sur un dépôt public :

> Considère la clé comme compromise : des robots scannent GitHub en continu.

Pas de blague. La marche à suivre, direct.

## Installation

Il te faut [Claude Code](https://code.claude.com/docs/en/setup), Git, et Python 3 pour la page de réglages.

**1. Copie les deux skills**

macOS, Linux ou Git Bash :

```bash
git clone https://github.com/KilianBarbier/yapmode.git
mkdir -p ~/.claude/skills
cp -r yapmode/yapmode yapmode/set-boundaries ~/.claude/skills/
```

<details>
<summary>Windows (PowerShell)</summary>

```powershell
git clone https://github.com/KilianBarbier/yapmode.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force yapmode\yapmode, yapmode\set-boundaries "$HOME\.claude\skills\"
```

</details>

**2. Active-le partout**

Ajoute ces lignes à `~/.claude/CLAUDE.md` :

```markdown
# YapMode
- Au début de chaque conversation, avant la première réponse, charger le skill `yapmode` (outil Skill) et l'appliquer aux réponses de chat et aux récaps de fin de tâche. Réglages : `/set-boundaries`.
```

Tu préfères l'inviter au cas par cas ? Saute cette étape et tape `/yapmode`.

**3. Ouvre une nouvelle conversation** et montre-lui ton pire bug.

## Réglages

Tape `/set-boundaries`. Une page s'ouvre dans ton navigateur, avec un aperçu qui change à chaque clic.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/reglages-dark.png">
  <img src="docs/reglages-light.png" alt="Réglages de la dose et du style : fréquence, conduite quand c'est grave, cinq niveaux de ton et cible des piques" width="100%">
</picture>

- **La dose :** de « Jamais » à « Souvent ».
- **Le style :** familiarité, absurde, sarcasme, humour noir, grossièreté.
- **La cible :** le code seulement, ou toi aussi.
- **Tes univers :** les sujets où il peut piocher un peu plus souvent.
- **Les interdits :** 18 thèmes à bannir d'un clic, et tes propres mots.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/bannir-dark.png">
  <img src="docs/bannir-light.png" alt="Thèmes et mots bannis : Politique, Religion et belle-mère apparaissent barrés en rouge" width="100%">
</picture>

Tu peux aussi le dire dans la conversation :

| Tu écris | Effet |
|:--|:--|
| « Bannis la politique » | Enregistré dans tes réglages |
| « Arrête les blagues » | Silence jusqu'à la fin de la conversation |
| « Lâche-toi » | Plus libre jusqu'à la fin de la conversation |

<details>
<summary><b>Toutes les options du fichier <code>~/.claude/yapmode.json</code></b></summary>

<br>

| Clé | Défaut | Valeurs | Effet |
|:--|:--|:--|:--|
| `frequency` | `15` | 0 à 15 | 0 : jamais. 10 : environ une réponse sur trois. 15 : environ une sur deux. |
| `levels.familiarite` | `75` | 0 à 100 | À quel point ça parle comme à l'oral |
| `levels.absurde` | `75` | 0 à 100 | À quel point ça déraille |
| `levels.sarcasme` | `30` | 0 à 100 | L'ironie |
| `levels.humour_noir` | `20` | 0 à 100 | La fatalité et les fins tragiques |
| `levels.grossierete` | `0` | 0 à 100 | Les gros mots |
| `target` | `"code"` | `"code"`, `"user"` | Avec `"user"`, tu peux prendre une pique |
| `banned_fields` | `[]` | liste | Thèmes interdits de blague |
| `banned_words` | `[]` | liste | Mots et sujets interdits de blague |
| `favorite_topics` | `[]` | liste | Univers préférés, une image sur trois au plus |
| `critical_guard` | `true` | `true`, `false` | Coupe l'humour sur les sujets graves |

Sans ce fichier, les valeurs par défaut s'appliquent. Pour y revenir, supprime-le.

</details>

## Comment ça marche

```mermaid
flowchart LR
    A[Ton message] --> B{C'est grave ?}
    B -- oui --> S[Réponse sobre]
    B -- non --> C{Un détail précis<br/>prête à réagir ?}
    C -- non --> S
    C -- oui --> D{Banni ou<br/>déjà fait ?}
    D -- oui --> S
    D -- non --> T[Une touche,<br/>puis la solution]
```

- **Une touche par réponse, maximum.** Souvent zéro.
- **Rien dans ton travail.** Ni le code, ni les commandes, ni les commits, ni les fichiers.
- **Aucun stock de vannes.** Le skill décrit une façon de réagir. La blague part de ton bug à toi.
- **Jamais deux fois la même image** dans une conversation.
- **Il parle ta langue**, sans jouer au jeune.

```text
yapmode/
├── yapmode/SKILL.md          le ton : dosage, mécanique, garde-fous
├── set-boundaries/
│   ├── SKILL.md              la commande /set-boundaries
│   ├── server.py             le serveur local, sans dépendance
│   └── page.html             la page de réglages
└── docs/                     les images de ce README
```

## Questions

<details>
<summary><b>Mes réglages partent quelque part ?</b></summary>
<br>

La page les enregistre dans un fichier sur ta machine. Son petit serveur n'est accessible que depuis ton ordinateur et s'arrête dès que tu enregistres ou fermes, ou au bout de 30 minutes. Claude lit ensuite ce fichier pour adapter ses réponses, comme n'importe quel fichier que tu lui confies.
</details>

<details>
<summary><b>Il respecte vraiment la dose ?</b></summary>
<br>

Il la vise, il ne la mesure pas. C'est une consigne donnée à un modèle, pas un compteur. Il y aura des bides.
</details>

<details>
<summary><b>Un mot banni disparaît aussi des réponses sérieuses ?</b></summary>
<br>

Non. Il est interdit de blague, c'est tout. Si la réponse technique en a besoin, il reste.
</details>

<details>
<summary><b>Je peux changer le ton ?</b></summary>
<br>

Oui, dans `yapmode/SKILL.md`, section « Mécanique ». Deux pièges :

- **N'illustre pas une règle avec une blague**, sinon Claude la ressort partout. On a essayé.
- **Garde les mêmes valeurs par défaut** dans `yapmode/SKILL.md` et `set-boundaries/server.py`.
</details>

<details>
<summary><b>Comment je le désinstalle ?</b></summary>
<br>

Supprime `yapmode` et `set-boundaries` dans `~/.claude/skills/`, le fichier `~/.claude/yapmode.json` s'il existe, et la section YapMode de ton `CLAUDE.md`. Claude redevient sérieux. Dommage.
</details>

## Licence

[MIT](LICENSE). Sers-toi.
