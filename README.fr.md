<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/banniere-dark.png">
  <img src="docs/banniere-light.png" alt="YapMode. Claude répond comme un pro. Et de temps en temps, il craque." width="100%">
</picture>

<br><br>

[English](README.md) &nbsp;|&nbsp; **Français**

![Statut : bêta](https://img.shields.io/badge/statut-b%C3%AAta-d1531f)
[![Claude Code](https://img.shields.io/badge/Claude_Code-skill-1d1d20)](https://code.claude.com/docs/en/skills)
[![Python 3](https://img.shields.io/badge/Python-3-1d1d20)](https://www.python.org/)
[![Dépendances : zéro](https://img.shields.io/badge/d%C3%A9pendances-z%C3%A9ro-1d1d20)](#installation)
[![Licence MIT](https://img.shields.io/badge/licence-MIT-ffe3a0)](LICENSE)

**[Exemples](#ce-que-ça-donne)** &nbsp;|&nbsp; **[Installation](#installation)** &nbsp;|&nbsp; **[Réglages](#réglages)** &nbsp;|&nbsp; **[Fonctionnement](#comment-ça-marche)** &nbsp;|&nbsp; **[Questions](#questions)**

</div>

YapMode est un skill pour [Claude Code](https://code.claude.com/docs). Il laisse Claude lâcher **une** phrase absurde quand le bug, ou la victoire, le mérite, puis donner la solution comme si de rien n'était. Quand c'est grave, il se tait.

## Ce que ça donne

Des vraies réponses, sorties pendant les essais. Aucune n'est écrite dans le skill.

| Situation | Claude lâche |
|:--|:--|
| Un compresseur maison passe 10 % devant son concurrent | « Mais qu'ils viennent, qu'ils ramènent leurs fichiers, on les leur rend plus petits ! » |
| Une page d'accueil passe de 48 à 100 sur Lighthouse, le concurrent est à 71 | « Vingt-neuf points d'avance, et on partait 23 derrière, mais qu'ils prennent leur temps surtout, nous on est bien là ! » |
| `0.1 + 0.2` ne fait pas `0.3` | « Ce petit 4 tout au bout, là, personne lui a rien demandé. » |
| Une base à choisir pour 15 personnes | « Monter un PostgreSQL serait franchement patapouf. » |
| Un process Node traîne depuis mardi | « Depuis mardi ?! Mais on était jeunes, mardi. » |
| Le rappel de 9 h part à 8 h | « J'ai mis Paris. Personne a parlé de Paris, et moi j'ai mis Paris. » |
| 60 000 lignes de PHP passent en Rust pour vendredi | « Vendredi. Mais vendredi de quelle année, il a précisé ? » |

Et pour une clé AWS poussée sur un dépôt public :

> Considère la clé comme compromise : des robots scannent GitHub en continu.

Pas de blague. La marche à suivre, direct.

## Installation

Prérequis : [Claude Code](https://code.claude.com/docs/en/setup), Git, et Python 3 pour la page de réglages.

**1. Copier les deux skills**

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

**2. Activer YapMode partout**

Ajouter ces lignes à `~/.claude/CLAUDE.md` :

```markdown
# YapMode
- Au début de chaque conversation, avant la première réponse, charger le skill `yapmode` (outil Skill) et l'appliquer aux réponses de chat et aux récaps de fin de tâche. Réglages : `/set-boundaries`.
```

Pour l'inviter au cas par cas, sauter cette étape et taper `/yapmode`.

**3. Ouvrir une nouvelle conversation** et lui montrer le pire bug du moment.

## Réglages

Taper `/set-boundaries`. Une page s'ouvre dans le navigateur, avec un aperçu qui change à chaque clic.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/reglages-dark.png">
  <img src="docs/reglages-light.png" alt="Réglages de la dose et du style : fréquence, conduite quand c'est grave, cinq niveaux de ton et cible des piques" width="100%">
</picture>

- **La dose :** de « Jamais » à « Très souvent ».
- **Le style :** familiarité, absurde, sarcasme, humour noir, grossièreté.
- **La cible :** le code seulement, ou aussi la personne qui l'a écrit.
- **Les univers préférés :** les sujets où il peut piocher un peu plus souvent.
- **Les interdits :** 18 thèmes à bannir d'un clic, plus une liste de mots libre.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/bannir-dark.png">
  <img src="docs/bannir-light.png" alt="Thèmes et mots bannis : Politique, Religion et belle-mère apparaissent barrés en rouge" width="100%">
</picture>

Tout peut aussi se demander dans la conversation :

| Message | Effet |
|:--|:--|
| « Bannis la politique » | Enregistré dans les réglages |
| « Arrête les blagues » | Silence jusqu'à la fin de la conversation |
| « Lâche-toi » | Plus libre jusqu'à la fin de la conversation |

<details>
<summary><b>Toutes les options du fichier <code>~/.claude/yapmode.json</code></b></summary>

<br>

| Clé | Défaut | Valeurs | Effet |
|:--|:--|:--|:--|
| `frequency` | `15` | 0 à 20 | 0 : jamais. 10 : environ une réponse sur trois. 15 : environ une sur deux. 20 : environ deux sur trois. |
| `levels.familiarite` | `75` | 0 à 100 | À quel point ça parle comme à l'oral |
| `levels.absurde` | `75` | 0 à 100 | À quel point ça déraille |
| `levels.sarcasme` | `30` | 0 à 100 | L'ironie |
| `levels.humour_noir` | `20` | 0 à 100 | La fatalité et les fins tragiques |
| `levels.grossierete` | `0` | 0 à 100 | Les gros mots |
| `target` | `"code"` | `"code"`, `"user"` | Avec `"user"`, les piques peuvent aussi viser l'utilisateur |
| `banned_fields` | `[]` | liste | Thèmes interdits de blague |
| `banned_words` | `[]` | liste | Mots et sujets interdits de blague |
| `favorite_topics` | `[]` | liste | Univers préférés, une image sur trois au plus |
| `critical_guard` | `true` | `true`, `false` | Coupe l'humour sur les sujets graves |

Sans ce fichier, les valeurs par défaut s'appliquent. Pour y revenir, le supprimer.

</details>

## Comment ça marche

```mermaid
flowchart LR
    A[Message] --> B{C'est grave ?}
    B -- oui --> S[Réponse sobre]
    B -- non --> C{Un détail précis<br/>prête à réagir ?}
    C -- non --> S
    C -- oui --> D{Banni ou<br/>déjà fait ?}
    D -- oui --> S
    D -- non --> T[Une touche,<br/>puis la solution]
```

- **Une touche par réponse, maximum.** Souvent zéro.
- **Rien dans le travail livré.** Ni le code, ni les commandes, ni les commits, ni les fichiers.
- **L'humeur suit la situation.** Panique quand ça casse, fanfaronnade quand ça gagne, si la victoire est vraiment mesurée.
- **Aucun stock de vannes.** Le skill décrit une façon de réagir. La blague part du bug en cours.
- **Jamais deux fois la même image** dans une conversation.
- **La langue de la conversation**, sans jouer au jeune.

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
<summary><b>Les réglages partent quelque part ?</b></summary>
<br>

La page les enregistre dans un fichier local. Son petit serveur n'est accessible que depuis l'ordinateur où il tourne, et s'arrête après « Enregistrer » ou « Fermer sans enregistrer », ou au bout de 30 minutes. Claude lit ensuite ce fichier pour adapter ses réponses, comme n'importe quel fichier qui lui est confié.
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
<summary><b>Le ton peut se modifier ?</b></summary>
<br>

Oui, dans `yapmode/SKILL.md`, sections « Humeur » et « Écrire la touche ». Deux pièges :

- **Ne pas illustrer une règle avec une blague**, sinon Claude la ressort partout. Testé, regretté.
- **Garder les mêmes valeurs par défaut** dans `yapmode/SKILL.md` et `set-boundaries/server.py`.
</details>

<details>
<summary><b>Comment désinstaller ?</b></summary>
<br>

Supprimer `yapmode` et `set-boundaries` dans `~/.claude/skills/`, le fichier `~/.claude/yapmode.json` s'il existe, et la section YapMode de `CLAUDE.md`. Claude redevient sérieux. Dommage.
</details>

## Licence

[MIT](LICENSE). Réutilisation libre.
