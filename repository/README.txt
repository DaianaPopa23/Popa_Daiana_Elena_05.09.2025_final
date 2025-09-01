README - Popa_Daiana_Elena_05.09.2025_final Project
===================================================

Descriere
---------
Acest proiect este o aplicație Python ce utilizează o structură modulară, incluzând baze de date locale și logica aferentă gestionării datelor.

Structura proiectului
---------------------
- main.py              -> Scriptul principal pentru rularea aplicației.
- database/            -> Conține fișierele bazei de date și modulul de interacțiune cu baza de date.
  - content.db
  - tours.db
  - db.py
- modele/              -> Conține modelele de date definite pentru aplicație.
  - models.py
- repository/          -> Conține logica repository pentru gestionarea interacțiunilor dintre date și aplicație.
  - repos.py

Cerințe
--------
- Python 3.10+ (testat cu Python 3.13)
- Librării Python necesare (se recomandă crearea unui mediu virtual):

    pip install -r requirements.txt

Dacă fișierul requirements.txt nu este disponibil, instalează manual pachetele utilizate în proiect.

Instrucțiuni de instalare
-------------------------
1. Descarcă și dezarhivează proiectul.
2. Creează un mediu virtual:
   
   python -m venv venv
   source venv/bin/activate   (Linux/Mac)
   venv\Scripts\activate   (Windows)

3. Instalează dependențele:
   
   pip install -r requirements.txt

4. Rulează aplicația:
   
   python main.py

Note suplimentare
-----------------
- Baza de date locală se află în folderul `database`.
- Asigură-te că ai permisiuni de scriere în directorul proiectului.

Autor
------
Popa Daiana Elena
Data: 05.09.2025
