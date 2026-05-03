# Mini Projet WALL-E Robot 🤖

Mini-projet inspiré du dépôt [WALL-E-Replica](https://github.com/marcguedon/WALL-E-Replica), qui utilise ROS2, Raspberry Pi et une interface web pour donner vie à une réplique de WALL-E.

Cette version est volontairement simplifiée : elle fournit une base propre pour simuler ou contrôler un petit robot WALL-E avec Python, une interface web légère, et une structure prête pour GitHub.

## Objectifs

- Comprendre la structure d'un projet robotique inspiré de WALL-E
- Créer une petite interface web de contrôle
- Simuler des commandes simples : avancer, reculer, tourner, arrêter
- Préparer une base pour intégrer plus tard ROS2, Raspberry Pi ou des moteurs réels

## Structure du projet

```text
walle-mini-project/
├── src/
│   ├── robot_controller.py
│   └── main.py
├── web/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── docs/
│   └── project_description.md
├── requirements.txt
├── .gitignore
├── LICENSE
└── .github/workflows/python-check.yml
```

## Installation

```bash
pip install -r requirements.txt
```

## Lancer la simulation en console

```bash
python src/main.py
```

## Lancer l'interface web

```bash
python -m http.server 8000 -d web
```

Puis ouvrir :

```text
http://localhost:8000
```

## Idées d'amélioration

- Ajouter une caméra Raspberry Pi
- Connecter les commandes à des moteurs réels
- Ajouter ROS2 Humble
- Ajouter un mode automatique
- Ajouter une reconnaissance d'obstacles

## Crédit

Projet inspiré de WALL-E-Replica par marcguedon, disponible sous licence MIT.
