# NewsHub

NewsHub este o aplicatie web de tip agregator de stiri, scrisa in Python folosind framework-ul Flask. Aplicatia preia articole din diverse feed-uri RSS publice (Sport, Tech, Stiri generale), le stocheaza intr-o baza de date locala SQLite si le afiseaza intr-o interfata web simpla si curata.

Utilizatorii inregistrati beneficiaza de functii suplimentare, precum salvarea articolelor preferate intr-o lista de favorite si salvarea istoricului de cautari pentru acces rapid la noutati.

## Cerinte si Dependente

Proiectul utilizeaza urmatoarele pachete Python:
- **Flask**: Framework-ul web principal.
- **Flask-SQLAlchemy**: Pentru interactiunea cu baza de date SQLite folosind modele ORM.
- **Flask-Login**: Pentru managementul sesiunilor de utilizatori (autentificare/deconectare).
- **feedparser**: Pentru descarcarea si procesarea feed-urilor RSS.
- **Werkzeug**: Pentru hashing-ul securizat al parolelor.

Toate aceste dependente sunt listate in fisierul `requirements.txt`.

## Instructiuni de Rulare

Urmeaza pasii de mai jos pentru a configura si porni aplicatia pe masina ta:

### 1. Deschide un terminal in folderul proiectului
Asigura-te ca terminalul tau este pozitionat in directorul radacina al proiectului (unde se afla fisierul `app.py`).

### 2. Creeaza si activeaza un mediu virtual (Optional, dar recomandat)
Pentru a evita conflictele intre dependente, poti crea un mediu virtual ruland urmatoarele comenzi:

**Pe Windows (PowerShell/CMD):**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instaleaza dependentele necesare
Ruleaza comanda de mai jos pentru a instala toate librariile necesare din `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Ruleaza aplicatia
Porneste serverul local de dezvoltare ruland scriptul principal:
```bash
python app.py
```

### 5. Acceseaza aplicatia in browser
Dupa pornirea serverului, deschide browserul tau preferat si acceseaza adresa:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Note Importante la Prima Rulare
- La prima pornire a aplicatiei, aceasta va crea automat fisierul bazei de date locala numit `newshub.db`.
- Tot la prima rulare, scriptul va interoga automat feed-urile RSS configurate si va popula baza de date cu primele stiri. Acest proces poate dura cateva secunde.
- Daca doresti vreodata sa resetezi baza de date (de exemplu pentru a reincarca stirile de la zero), poti sterge fisierul `newshub.db` si reporni aplicatia (`python app.py`).

## Structura Proiectului

- `app.py`: Logica principala a aplicatiei, rutele web si configurarea sesiunilor.
- `models.py`: Schemele bazei de date (User, Category, Article, SavedSearch).
- `rss_parser.py`: Logica de descarcare si procesare a stirilor prin RSS.
- `requirements.txt`: Lista cu dependentele aplicatiei.
- `templates/`: Folderele cu fisierele HTML (sabloane Jinja2).
- `static/`: Contine fisierul CSS (`style.css`) pentru aspectul vizual.

