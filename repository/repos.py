from database.db import get_conn, TOURS_DB, CONTENT_DB
from modele.models import Tur, Post, Testimonial, TeamMember, Collaboration, ContactMessage, Subscriber

class ToursRepo:
    def create(self, t: Tur):
        conn = get_conn(TOURS_DB); cur = conn.cursor()
        cur.execute(
            "INSERT INTO tours(title, region, difficulty, days, price, description) VALUES (?,?,?,?,?,?)",
            (t.title, t.region, t.difficulty, t.days, t.price, t.description)
        )
        conn.commit(); new_id = cur.lastrowid; conn.close()
        return new_id

    def list_all(self):
        conn = get_conn(TOURS_DB); cur = conn.cursor()
        cur.execute("SELECT id, title, region, difficulty, days, price, description FROM tours ORDER BY id DESC")
        rows = cur.fetchall(); conn.close()
        return [Tur(*r) for r in rows]

    def get(self, tid: int):
        conn = get_conn(TOURS_DB); cur = conn.cursor()
        cur.execute("SELECT id, title, region, difficulty, days, price, description FROM tours WHERE id=?", (tid,))
        row = cur.fetchone(); conn.close()
        return Tur(*row) if row else None

    def update(self, t: Tur):
        if t.id is None: raise ValueError("Turul trebuie să aibă id pentru update.")
        conn = get_conn(TOURS_DB); cur = conn.cursor()
        cur.execute(
            "UPDATE tours SET title=?, region=?, difficulty=?, days=?, price=?, description=? WHERE id=?",
            (t.title, t.region, t.difficulty, t.days, t.price, t.description, t.id)
        )
        conn.commit(); conn.close()
        return True

    def delete(self, tid: int):
        conn = get_conn(TOURS_DB); cur = conn.cursor()
        cur.execute("DELETE FROM tours WHERE id=?", (tid,))
        conn.commit(); deleted = cur.rowcount; conn.close()
        return deleted > 0


class PostsRepo:
    def create(self, p: Post):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("INSERT INTO posts(title, body) VALUES (?,?)", (p.title, p.body))
        conn.commit(); new_id = cur.lastrowid; conn.close()
        return new_id

    def list_all(self):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, title, body FROM posts ORDER BY id DESC")
        rows = cur.fetchall(); conn.close()
        return [Post(*r) for r in rows]

    def get(self, pid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, title, body FROM posts WHERE id=?", (pid,))
        row = cur.fetchone(); conn.close()
        return Post(*row) if row else None

    def update(self, p: Post):
        if p.id is None: raise ValueError("Postul trebuie să aibă id pentru update.")
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("UPDATE posts SET title=?, body=? WHERE id=?", (p.title, p.body, p.id))
        conn.commit(); conn.close()
        return True

    def delete(self, pid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("DELETE FROM posts WHERE id=?", (pid,))
        conn.commit(); deleted = cur.rowcount; conn.close()
        return deleted > 0


class TestimonialsRepo:
    def create(self, t: Testimonial):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("INSERT INTO testimonials(author, rating, content) VALUES (?,?,?)",
                    (t.author, t.rating, t.content))
        conn.commit(); new_id = cur.lastrowid; conn.close()
        return new_id

    def list_all(self):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, author, rating, content FROM testimonials ORDER BY id DESC")
        rows = cur.fetchall(); conn.close()
        return [Testimonial(*r) for r in rows]

    def get(self, tid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, author, rating, content FROM testimonials WHERE id=?", (tid,))
        row = cur.fetchone(); conn.close()
        return Testimonial(*row) if row else None

    def update(self, t: Testimonial):
        if t.id is None: raise ValueError("Testimonialul trebuie să aibă id pentru update.")
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("UPDATE testimonials SET author=?, rating=?, content=? WHERE id=?",
                    (t.author, t.rating, t.content, t.id))
        conn.commit(); conn.close()
        return True

    def delete(self, tid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("DELETE FROM testimonials WHERE id=?", (tid,))
        conn.commit(); deleted = cur.rowcount; conn.close()
        return deleted > 0


class TeamRepo:
    def create(self, m: TeamMember):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("INSERT INTO team_members(name, role, experience_years, bio) VALUES (?,?,?,?)",
                    (m.name, m.role, m.experience_years, m.bio))
        conn.commit(); new_id = cur.lastrowid; conn.close()
        return new_id

    def list_all(self):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, name, role, experience_years, bio FROM team_members ORDER BY id DESC")
        rows = cur.fetchall(); conn.close()
        return [TeamMember(*r) for r in rows]

    def get(self, mid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, name, role, experience_years, bio FROM team_members WHERE id=?", (mid,))
        row = cur.fetchone(); conn.close()
        return TeamMember(*row) if row else None

    def update(self, m: TeamMember):
        if m.id is None: raise ValueError("Membrul trebuie să aibă id pentru update.")
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("UPDATE team_members SET name=?, role=?, experience_years=?, bio=? WHERE id=?",
                    (m.name, m.role, m.experience_years, m.bio, m.id))
        conn.commit(); conn.close()
        return True

    def delete(self, mid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("DELETE FROM team_members WHERE id=?", (mid,))
        conn.commit(); deleted = cur.rowcount; conn.close()
        return deleted > 0


class CollabRepo:
    def create(self, c: Collaboration):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("INSERT INTO collaborations(partner, project_name, summary, link) VALUES (?,?,?,?)",
                    (c.partner, c.project_name, c.summary, c.link))
        conn.commit(); new_id = cur.lastrowid; conn.close()
        return new_id

    def list_all(self):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, partner, project_name, summary, link FROM collaborations ORDER BY id DESC")
        rows = cur.fetchall(); conn.close()
        return [Collaboration(*r) for r in rows]

    def get(self, cid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, partner, project_name, summary, link FROM collaborations WHERE id=?", (cid,))
        row = cur.fetchone(); conn.close()
        return Collaboration(*row) if row else None

    def update(self, c: Collaboration):
        if c.id is None: raise ValueError("Colaborarea trebuie să aibă id pentru update.")
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("UPDATE collaborations SET partner=?, project_name=?, summary=?, link=? WHERE id=?",
                    (c.partner, c.project_name, c.summary, c.link, c.id))
        conn.commit(); conn.close()
        return True

    def delete(self, cid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("DELETE FROM collaborations WHERE id=?", (cid,))
        conn.commit(); deleted = cur.rowcount; conn.close()
        return deleted > 0


class ContactRepo:
    def create(self, m: ContactMessage):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("INSERT INTO contact_messages(name, email, message) VALUES (?,?,?)",
                    (m.name, m.email, m.message))
        conn.commit(); new_id = cur.lastrowid; conn.close()
        return new_id

    def list_all(self):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, name, email, message FROM contact_messages ORDER BY id DESC")
        rows = cur.fetchall(); conn.close()
        return [ContactMessage(*r) for r in rows]

    def get(self, mid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, name, email, message FROM contact_messages WHERE id=?", (mid,))
        row = cur.fetchone(); conn.close()
        return ContactMessage(*row) if row else None

    def update(self, m: ContactMessage):
        if m.id is None: raise ValueError("Mesajul trebuie să aibă id pentru update.")
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("UPDATE contact_messages SET name=?, email=?, message=? WHERE id=?",
                    (m.name, m.email, m.message, m.id))
        conn.commit(); conn.close()
        return True

    def delete(self, mid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("DELETE FROM contact_messages WHERE id=?", (mid,))
        conn.commit(); deleted = cur.rowcount; conn.close()
        return deleted > 0


class NewsletterRepo:
    def subscribe(self, s: Subscriber):
        return self.create(s)

    def create(self, s: Subscriber):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("INSERT OR IGNORE INTO newsletter_subscribers(email) VALUES (?)", (s.email,))
        conn.commit(); new_id = cur.lastrowid; conn.close()
        return new_id

    def list_all(self):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, email FROM newsletter_subscribers ORDER BY id DESC")
        rows = cur.fetchall(); conn.close()
        return [Subscriber(*r) for r in rows]

    def get(self, sid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("SELECT id, email FROM newsletter_subscribers WHERE id=?", (sid,))
        row = cur.fetchone(); conn.close()
        return Subscriber(*row) if row else None

    def update(self, s: Subscriber):
        if s.id is None: raise ValueError("Subscriberul trebuie să aibă id pentru update.")
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("UPDATE newsletter_subscribers SET email=? WHERE id=?", (s.email, s.id))
        conn.commit(); conn.close()
        return True

    def delete(self, sid: int):
        conn = get_conn(CONTENT_DB); cur = conn.cursor()
        cur.execute("DELETE FROM newsletter_subscribers WHERE id=?", (sid,))
        conn.commit(); deleted = cur.rowcount; conn.close()
        return deleted > 0
