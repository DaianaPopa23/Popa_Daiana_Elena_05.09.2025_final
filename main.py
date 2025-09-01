from database.db import init_all
from repository.repos import ToursRepo, PostsRepo, TestimonialsRepo, TeamRepo, CollabRepo, ContactRepo, NewsletterRepo
from modele.models import Tur, Post, Testimonial, TeamMember, Collaboration, ContactMessage, Subscriber

class App:
    def __init__(self):
        self.tours = ToursRepo()
        self.posts = PostsRepo()
        self.testimonials = TestimonialsRepo()
        self.team = TeamRepo()
        self.collabs = CollabRepo()
        self.contact = ContactRepo()
        self.news = NewsletterRepo()

        # Listă STATICĂ de tururi gratuite
        self.static_free_tours = [
            "Tur de acomodare 30 min",
            "Plimbare oraș 45 min",
            "Inițiere Enduro 20 min"
        ]
        # Listă DINAMICĂ adăugată de utilizator
        self.user_free_tours = []

    # Utilitare simple
    def read_int(self, text, default=None):
        val = input(f"{text}{' ['+str(default)+']' if default is not None else ''}: ").strip()
        if val == "" and default is not None: return default
        try: return int(val)
        except: print("Număr invalid."); return self.read_int(text, default)

    def read_float(self, text, default=None):
        val = input(f"{text}{' ['+str(default)+']' if default is not None else ''}: ").strip()
        if val == "" and default is not None: return default
        try: return float(val)
        except: print("Număr zecimal invalid."); return self.read_float(text, default)

    def read_str(self, text):
        val = input(f"{text}: ").strip()
        if val == "": print("Câmp obligatoriu."); return self.read_str(text)
        return val

    # Seed: adaugă câteva tururi dacă nu există nimic
    def ensure_seed(self):
        if not self.tours.list_all():
            sample = [
                Tur(None, "Transalpina Ride", "Alba", "Easy", 2, 199.0, "Plimbare pe Transalpina"),
                Tur(None, "Enduro Apuseni", "Cluj", "Medium", 3, 349.5, "Enduro prin Apuseni"),
                Tur(None, "Carpathian Hardcore", "Brașov", "Hard", 4, 599.9, "Trasee grele în Carpați"),
                Tur(None, "Maramureș Explorer", "Maramureș", "Medium", 2, 249.0, "Sate și dealuri"),
            ]
            for t in sample:
                self.tours.create(t)

    # --- Tururi (servicii) ---
    
    def menu_tours(self):
        while True:
            print("-- Tururi --")
            print("1. Listează tururi")
            print("2. Detalii tur")
            print("3. Adaugă tur")
            print("4. Actualizează tur")
            print("5. Șterge tur")
            print("0. Înapoi")
            op = input("Alege: ").strip()
            if op == "1":
                items = self.tours.list_all()
                if not items: print("Nu există tururi încă.")
                for t in items:
                    print(f"#{t.id} | {t.title} | {t.region} | {t.difficulty} | {t.days} zile | {t.price} EUR")
            elif op == "2":
                tid = self.read_int("ID tur", 1)
                t = self.tours.get(tid)
                if t: print(f"[{t.title}]Regiune: {t.region}Dificultate: {t.difficulty}Zile: {t.days}Preț: {t.price} EURDescriere: {t.description or '-'}")
                else: print("Nu există tur cu acest ID.")
            elif op == "3":
                title = self.read_str("Titlu"); region = self.read_str("Regiune"); difficulty = self.read_str("Dificultate")
                days = self.read_int("Număr zile", 1); price = self.read_float("Preț EUR", 0.0)
                desc = input("Descriere (opțional): ").strip() or None
                new_id = self.tours.create(Tur(None, title, region, difficulty, days, price, desc))
                print("Adăugat tur #", new_id)
            elif op == "4":
                tid = self.read_int("ID tur", 1)
                t = self.tours.get(tid)
                if not t:
                    print("Nu există tur cu acest ID.")
                else:
                    print("Lasă câmpul gol pentru a păstra valoarea curentă.")
                    title = input(f"Titlu [{t.title}]: ").strip() or t.title
                    region = input(f"Regiune [{t.region}]: ").strip() or t.region
                    difficulty = input(f"Dificultate [{t.difficulty}]: ").strip() or t.difficulty
                    days = input(f"Zile [{t.days}]: ").strip() or t.days
                    price = input(f"Preț [{t.price}]: ").strip() or t.price
                    desc = input(f"Descriere [{t.description or '-'}]: ").strip() or t.description
                    t.title, t.region, t.difficulty, t.days, t.price, t.description = title, region, difficulty, int(days), float(price), desc
                    self.tours.update(t)
                    print("Tur actualizat.")
            elif op == "5":
                tid = self.read_int("ID tur", 1)
                ok = self.tours.delete(tid)
                print("Tur șters." if ok else "Nu s-a găsit turul.")
            elif op == "0":
                break
            else:
                print("Opțiune invalidă.")


    # --- Portofoliu / Colaborări ---
    def menu_collabs(self):
        while True:
            print("\n-- Portofoliu / Colaborări --\n1. Listează colaborări\n2. Adaugă colaborare\n0. Înapoi")
            op = input("Alege: ").strip()
            if op == "1":
                items = self.collabs.list_all()
                if not items: print("Nu există colaborări încă.")
                for c in items:
                    print(f"#{c.id} | {c.partner} – {c.project_name} | {c.link or '-'}\n  {c.summary or ''}")
            elif op == "2":
                partner = self.read_str("Partener"); project = self.read_str("Nume proiect")
                summary = input("Rezumat (opțional): ").strip() or None
                link = input("Link (opțional): ").strip() or None
                new_id = self.collabs.create(Collaboration(None, partner, project, summary, link))
                print("Adăugată colaborare #", new_id)
            elif op == "0": break
            else: print("Opțiune invalidă.")

    # --- Echipa ---
    def menu_team(self):
        while True:
            print("\n-- Echipa --\n1. Listează membri\n2. Adaugă membru\n0. Înapoi")
            op = input("Alege: ").strip()
            if op == "1":
                items = self.team.list_all()
                if not items: print("Nu există membri încă.")
                for m in items:
                    print(f"#{m.id} | {m.name} – {m.role} | {m.experience_years} ani exp.\n  {m.bio or ''}")
            elif op == "2":
                name = self.read_str("Nume"); role = self.read_str("Rol"); exp = self.read_int("Ani experiență", 0)
                bio = input("Bio (opțional): ").strip() or None
                new_id = self.team.create(TeamMember(None, name, role, exp, bio))
                print("Adăugat membru #", new_id)
            elif op == "0": break
            else: print("Opțiune invalidă.")

    # --- Testimoniale ---
    def menu_testimonials(self):
        while True:
            print("\n-- Testimoniale --\n1. Listează testimoniale\n2. Adaugă testimonial\n0. Înapoi")
            op = input("Alege: ").strip()
            if op == "1":
                items = self.testimonials.list_all()
                if not items: print("Nu există testimoniale încă.")
                for t in items:
                    print(f"#{t.id} | {t.author} – {t.rating}/5\n  {t.content}")
            elif op == "2":
                author = self.read_str("Autor"); rating = self.read_int("Rating (1-5)", 5); content = self.read_str("Conținut")
                new_id = self.testimonials.create(Testimonial(None, author, rating, content))
                print("Adăugat testimonial #", new_id)
            elif op == "0": break
            else: print("Opțiune invalidă.")

    # --- Blog / Știri ---
    def menu_posts(self):
        while True:
            print("\n-- Blog / Știri --\n1. Listează articole\n2. Adaugă articol\n0. Înapoi")
            op = input("Alege: ").strip()
            if op == "1":
                items = self.posts.list_all()
                if not items: print("Nu există articole încă.")
                for p in items:
                    prev = p.body if len(p.body) <= 80 else p.body[:80] + "..."
                    print(f"#{p.id} | {p.title}\n  {prev}")
            elif op == "2":
                title = self.read_str("Titlu"); body = self.read_str("Conținut")
                new_id = self.posts.create(Post(None, title, body))
                print("Creat articol #", new_id)
            elif op == "0": break
            else: print("Opțiune invalidă.")

    # --- Contact ---
    def menu_contact(self):
        print("\n-- Contact --")
        name = self.read_str("Nume"); email = self.read_str("Email"); message = self.read_str("Mesaj")
        new_id = self.contact.create(ContactMessage(None, name, email, message))
        print("Mesaj salvat #", new_id)

    # --- Newsletter ---
    def menu_newsletter(self):
        print("\n-- Newsletter --")
        email = self.read_str("Email")
        new_id = self.news.subscribe(Subscriber(None, email))
        if new_id: print("Te-ai abonat cu succes.")
        else: print("Probabil ești deja abonat.")

    # --- Structuri populate: list, set, dict, tuple ---
    def menu_structuri_date(self):
        print("\n-- Structuri de date: list, set, dict, tuple --")
        tours = self.tours.list_all()  # listă de Tur
        # Exemplu de variabilă bool
        este_activ = True
        print("Bool (este_activ):", este_activ)
        # ---- Exemple STATICE ----
        optiuni_tur = ("Enduro", "Adventure", "Relax")
        print("Tuple static (opțiuni tururi):", optiuni_tur)

        regiuni_unice = {"Alba", "Cluj", "Brașov", "Maramureș"}
        print("Set static (regiuni unice predefinite):", regiuni_unice)

        preturi_minime = {"Enduro": 299.0, "Adventure": 199.0, "Relax": 149.0}
        print("Dict static (preturi minime):", preturi_minime)

        # ---- Exemple DINAMICE ----

        # LIST
        lista_titluri = [t.title for t in tours]
        print("List (titluri tururi):", lista_titluri)

        # SET
        set_regiuni = {t.region for t in tours}
        print("Set (regiuni unice):", set_regiuni)

        # DICT (dificultate -> count)
        dict_dificultate = {}
        for t in tours:
            if t.difficulty not in dict_dificultate:
                dict_dificultate[t.difficulty] = 0
            dict_dificultate[t.difficulty] += 1
        print("Dict (dificultate -> count):", dict_dificultate)

        # DICT (id -> titlu)
        dict_tour_by_id = {t.id: t.title for t in tours}
        print("Dict (id -> titlu):", dict_tour_by_id)

        # TUPLE (exemple)
        if tours:
            primul = tours[0]
            tuplu_detalii = (primul.title, primul.days, primul.price)  # (titlu, zile, preț)
            print("Tuple (detalii primul tur):", tuplu_detalii)

        lista_tupluri = [(t.id, t.title) for t in tours]  # listă de tuple (id, titlu)
        print("Listă de tuple (id, titlu):", lista_tupluri)

        tuple_dificultati = tuple({t.difficulty for t in tours})  # tuple cu dificultăți unice
        print("Tuple (dificultăți unice):", tuple_dificultati)

        input("\nApasă Enter pentru a continua...")

    
    # --- Rezervare (cel mai ieftin tur este implicit gratuit; alt tur -> costul lui) ---
    # --- Rezervare (Cumperi 1 tur, primești 1 tur gratuit) ---
    # --- Rezervare (Cumperi 1 tur, primești 1 gratuit) ---
    def menu_rezervare(self):
        print("-- Rezervare tur (BOGO: cumperi 1, primești 1 gratuit) --")
        tours = self.tours.list_all()
        if not tours:
            print("Nu există tururi pentru rezervare.")
            return

        print("Tururi disponibile (cu preț):")
        for t in tours:
            print(f"#{t.id} - {t.title} | {t.price} EUR")

        # Alege turul PLĂTIT
        try:
            paid_id = int(input("Alege ID-ul turului PLĂTIT: ").strip())
        except ValueError:
            print("ID invalid.")
            return

        paid = None
        for t in tours:
            if t.id == paid_id:
                paid = t
                break
        if paid is None:
            print("ID inexistent.")
            return

        # Alege tipul turului GRATUIT
        print("Alege tipul turului GRATUIT:")
        print("1. Din lista predefinită (statică + adăugările tale)")
        print("2. Alt tur din listă (BOGO)")
        tip = input("Opțiune (1/2): ").strip()

        if tip == "1":
            free_name = self.choose_free_from_lists()
            total = paid.price
            print("--- Rezumat rezervare ---")
            print(f"PLĂTIT : #{paid.id} - {paid.title} | {paid.price} EUR")
            print(f"GRATUIT: {free_name} | 0 EUR (din lista predefinită)")
            print(f"TOTAL  : {total} EUR")
            input("Apasă Enter pentru a continua...")
            return

        # tip == 2 sau orice altceva => alege alt tur existent
        try:
            free_id = int(input("Alege ID-ul turului GRATUIT (altul decât cel plătit): ").strip())
        except ValueError:
            print("ID invalid.")
            return

        free = None
        for t in tours:
            if t.id == free_id:
                free = t
                break
        if free is None:
            print("ID inexistent pentru turul gratuit.")
            return

        if free.id == paid.id:
            # dacă utilizatorul alege același tur, oferim automat cel mai ieftin tur diferit ca gratuit
            others = [t for t in tours if t.id != paid.id]
            if not others:
                print("Nu există alt tur disponibil pentru gratuitate.")
                return
            free = min(others, key=lambda t: t.price)
            print(f"Nu poți alege același tur. Am selectat automat gratuit: #{free.id} - {free.title}")

        total = paid.price  # turul gratuit costă 0
        print("--- Rezumat rezervare ---")
        print(f"PLĂTIT : #{paid.id} - {paid.title} | {paid.price} EUR")
        print(f"GRATUIT: #{free.id} - {free.title} | 0 EUR")
        print(f"TOTAL  : {total} EUR")
        input("Apasă Enter pentru a continua...")



    def choose_free_from_lists(self):
        # Afișează opțiuni statice + cele adăugate de utilizator; permite adăugare dinamică
        print("\n-- Alege tur GRATUIT din listele predefinite --")
        while True:
            print("\n0. Adaugă un tur GRATUIT personalizat")
            idx = 1
            index_map = {}
            for name in self.static_free_tours:
                print(f"{idx}. {name}")
                index_map[idx] = ("static", name)
                idx += 1
            for name in self.user_free_tours:
                print(f"{idx}. {name} (utilizator)")
                index_map[idx] = ("user", name)
                idx += 1
            try:
                opt = int(input("Alege opțiunea: ").strip())
            except ValueError:
                print("Opțiune invalidă. Încearcă din nou.")
                continue
            if opt == 0:
                new_name = input("Nume tur gratuit personalizat: ").strip()
                if new_name:
                    self.user_free_tours.append(new_name)
                    print(f"Adăugat: {new_name}")
                else:
                    print("Numele nu poate fi gol.")
                continue
            if opt in index_map:
                _, name = index_map[opt]
                return name
            print("Opțiune invalidă. Încearcă din nou.")
    def run(self):
        init_all()
        self.ensure_seed()
        while True:
            print("\n=== Transilvania Enduro Tours ===")
            print("1. Tururi (servicii)")
            print("2. Portofoliu / Colaborări")
            print("3. Echipa")
            print("4. Testimoniale")
            print("5. Blog / Știri")
            print("6. Formular Contact")
            print("7. Abonare Newsletter")
            print("8. Structuri de date (list, set, dict, tuple)")
            print("9. Rezervare (BOGO: cumperi 1, primești 1)")
            print("0. Ieșire")
            op = input("Alege: ").strip()
            if op == "1": self.menu_tours()
            elif op == "2": self.menu_collabs()
            elif op == "3": self.menu_team()
            elif op == "4": self.menu_testimonials()
            elif op == "5": self.menu_posts()
            elif op == "6": self.menu_contact()
            elif op == "7": self.menu_newsletter()
            elif op == "8": self.menu_structuri_date()
            elif op == "9": self.menu_rezervare()
            elif op == "0": break
            else: print("Opțiune invalidă.")

if __name__ == "__main__":
    App().run()