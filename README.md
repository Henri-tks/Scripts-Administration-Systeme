# 🛠️ System Administration & Automation Scripts

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Bash](https://img.shields.io/badge/Shell-Bash-green)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)

## 📋 Aperçu
Ce dépôt regroupe une suite d'outils d'automatisation pour la maintenance serveur et la surveillance des ressources. Ces scripts sont conçus pour être déployés via **Crontab** ou exécutés à la demande pour des diagnostics rapides.

## 📂 Contenu du Repository

### 1. Nettoyeur Automatique de Logs (`auto_cleaner.py`)
Script Python conçu pour la rotation et le nettoyage des fichiers temporaires ou des logs obsolètes afin de prévenir la saturation disque.

* **Logique :** Scanne un répertoire cible et supprime les fichiers dont la date de modification dépasse le seuil configuré (par défaut : 7 jours).
* **Tech :** Module `os`, `shutil`, gestion des timestamps Epoch.

### 2. Moniteur de Santé Serveur (`server_health.sh`)
Script Shell (Bash) pour générer un rapport instantané sur l'état vital du serveur. Idéal pour être pipé vers un fichier de log ou une alerte mail.

* **Métriques surveillées :**
    * Espace disque (filtrage sur les montages physiques `/dev/`).
    * Utilisation RAM (Free/Used).
    * Top process consommateurs de CPU (détection des fuites ou surcharges).

## 🚀 Utilisation

### Prérequis
* Environnement Linux/Unix.
* Python 3 installé.
* Droits d'exécution sur les scripts (`chmod +x`).

### Installation
```bash
git clone [https://github.com/Henri-tks/sysadmin-automation-suite.git](https://github.com/Henri-tks/sysadmin-automation-suite.git)
cd sysadmin-automation-suite
chmod +x server_health.sh