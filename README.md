<p align="center">
  <img src=".github/readme/banner.svg" alt="Virtual Office" width="100%"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Django-4.2-092E20?style=for-the-badge&logo=django&logoColor=white"/>
  <img src="https://img.shields.io/badge/JavaScript-ES6-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black"/>
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white"/>
  <img src="https://img.shields.io/badge/Cohere-AI_Chatbot-39594D?style=for-the-badge"/>
</p>

<p align="center">
  <a href="#-aperçu">Aperçu</a> •
  <a href="#-applications-intégrées">Applications</a> •
  <a href="#-architecture">Architecture</a> •
  <a href="#-installation">Installation</a> •
  <a href="#-équipe">Équipe</a>
</p>

---

## ✨ Le projet

**Virtual Office** est un **système d'exploitation web** : après connexion, l'utilisateur retrouve un vrai bureau dans son navigateur, avec des fenêtres déplaçables et redimensionnables, une barre des tâches, un menu Démarrer et **14 applications** intégrées.

L'interface s'inspire du style **glassmorphism** de macOS : surfaces semi-transparentes, arrière-plans floutés et bordures subtiles.

<p align="center">
  <img src=".github/readme/tour.gif" alt="Visite animée de Virtual Office" width="92%"/>
</p>

### 🎬 Démo vidéo

https://github.com/user-attachments/assets/ee0385d2-8f4c-49fe-ac3e-3101999becc4

## 🖼️ Aperçu

<table>
  <tr>
    <td width="50%"><img src=".github/readme/shot-1.png" alt="Multi-fenêtres"/><p align="center"><b>Multi-fenêtres</b> : explorateur, terminal et calculatrice</p></td>
    <td width="50%"><img src=".github/readme/shot-2.png" alt="Jeu Alien Shooter"/><p align="center"><b>Alien Shooter</b> : jeu intégré (Phaser)</p></td>
  </tr>
  <tr>
    <td><img src=".github/readme/shot-3.png" alt="Agenda"/><p align="center"><b>Agenda</b> : vues mois, semaine et jour</p></td>
    <td><img src=".github/readme/shot-5.png" alt="Explorateur"/><p align="center"><b>Explorateur</b> : drive personnel et partagé</p></td>
  </tr>
  <tr>
    <td><img src=".github/readme/shot-6.png" alt="Horloge"/><p align="center"><b>Horloge</b> : chronomètre et minuteur</p></td>
    <td><img src=".github/readme/shot-8.png" alt="Connexion"/><p align="center"><b>Connexion</b> : authentification Django</p></td>
  </tr>
</table>

## 🧩 Applications intégrées

| | Application | Description |
|:-:|---|---|
| 📝 | **Bloc-notes** | Notes sauvegardées par utilisateur |
| 🧮 | **Calculatrice** | Calculatrice classique |
| 📁 | **Explorateur** | Fichiers et dossiers, drive personnel et drive commun |
| 🎵 | **Lecteur de musique** | Recherche et lecture de pistes |
| 🌤️ | **Météo** | Météo en temps réel (OpenWeatherMap) |
| ⏰ | **Horloge** | Horloge, chronomètre et minuteur |
| 💻 | **Terminal** | Terminal web intégré |
| 📅 | **Agenda** | Calendrier et événements |
| 🤖 | **Chatbot** | Assistant conversationnel propulsé par **Cohere AI** |
| 🎮 | **Jeux** | *Alien Shooter*, modes Arcade et Survie |
| 📽️ | **Lecteur multimédia** | Lecture vidéo et audio |
| 📰 | **Actualités** | Fil d'actualités et recherche (NewsAPI) |
| 🖼️ | **Photos** | Galerie, recherche et upload |
| 📈 | **Bourse** | Cours boursiers et graphiques Plotly (Alpha Vantage) |

## 🏗️ Architecture

```mermaid
flowchart LR
    U([👤 Utilisateur]) --> D[🖥️ Desktop<br/>fenêtres · taskbar · menu]
    D --> A1[📝 Notepad]
    D --> A2[📁 Explorer]
    D --> A3[🤖 Chatbot]
    D --> A4[📈 Stocks]
    D --> A5[… 10 autres apps]
    A3 -->|API| C[(Cohere AI)]
    A4 -->|API| AV[(Alpha Vantage)]
    D --> DB[(SQLite)]
```

Chaque application est une **app Django indépendante** (modèles, vues, templates) chargée dans une fenêtre du bureau. Le gestionnaire de fenêtres, le drag & drop et le redimensionnement sont écrits en **JavaScript natif**.

## 🚀 Installation

```bash
git clone https://github.com/Walidnsr/Virtual-office.git
cd Virtual-office

python -m venv venv
# Linux / macOS
source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env        # puis renseigner vos clés API
python manage.py migrate
python manage.py createdemo
python manage.py runserver
```

Ouvrir **http://127.0.0.1:8000** et se connecter avec le compte de démo **`demo` / `demo`**.

<details>
<summary><b>🔑 Variables d'environnement</b></summary>

| Variable | Utilisée par |
|---|---|
| `DJANGO_SECRET_KEY` | Django |
| `COHERE_API_KEY` | Chatbot |
| `OPENWEATHER_API_KEY` | Météo |
| `ALPHAVANTAGE_API_KEY` | Bourse |
| `NEWSAPI_KEY` | Actualités |

Les clés ne sont jamais versionnées : elles sont lues depuis le fichier `.env`, qui est ignoré par Git.
</details>

## 👥 Équipe

Projet réalisé par **[Walid NASSIR ELHAK](https://github.com/Walidnsr)** avec Ilyes ACHAQ, Bastien ROBERT et Antoine MOUTIER.

<p align="center">
  <a href="https://www.linkedin.com/in/walid-nassir-elhak-0a4870224/"><img src="https://img.shields.io/badge/LinkedIn-Walid_NASSIR_ELHAK-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/></a>
</p>
