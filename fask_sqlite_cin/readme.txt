Application de Gestion de CIN (Cartes d'Identité Nationales)

Une application web d'administration CRUD (Create, Read, Update, Delete) simple et efficace, développée avec Flask et SQLite3. 
Elle permet de numériser, d'enregistrer et de gérer les informations liées aux Cartes d'Identité Nationales.  

🚀 FonctionnalitésEnregistrement complet : 

Formulaire détaillé pour ajouter de nouvelles entrées (Nom, Prénom, Filiation, Adresse, etc.).  
Gestion des duplicatas : Prise en charge automatique des mentions de duplicata.  
Mise à jour en temps réel : Modification rapide des informations d'un citoyen existant avec sécurisation des requêtes (requêtes préparées).  
Suppression : Retrait facile d'un enregistrement de la base de données.  
Base de données locale : Utilisation de SQLite pour une configuration rapide sans serveur lourd externe.  

🛠️ Technologies utiliséesBack-end : 

Python, Flask  Base de données : SQLite3  Front-end : HTML5, CSS3 / Bootstrap (Templates Jinja2)  

📦 Installation et LancementCloner le projet :git clone https://github.com/MirarySandratra/fask_sqlite_cin

2. **Installer les dépendances :**
   ```bash
pip install -r requirements.txt

Lancer l'application (cmd) : python app.py   L'application sera accessible locale sur `[http://127.0.0.1:5000/](http://127.0.0.1:5000/)`[cite: 1].

---

### 💡 Pour la description rapide de GitHub (le champ *Description* à droite du dépôt) :
> "Une application web CRUD minimale et performante développée avec Flask et SQLite pour la gestion et l'enregistrement de Cartes d'Identité Nationales."