from abc import ABC, abstractmethod

class Entity(ABC):
    def __init__(self, id):
        self._id = id

    @property
    def id(self): return self._id
    @id.setter
    def id(self, value): self._id = value

    @abstractmethod
    def to_dict(self): ...
    def __str__(self): return f"{self.__class__.__name__}(id={self.id})"


class Tur(Entity):
    def __init__(self, id, title, region, difficulty, days, price, description=None):
        super().__init__(id)
        self._title = title; self._region = region; self._difficulty = difficulty
        self._days = int(days); self._price = float(price); self._description = description

    @property
    def title(self): return self._title
    @title.setter
    def title(self, v):
        if not v: raise ValueError("Titlul nu poate fi gol."); self._title = v
        self._title = v

    @property
    def region(self): return self._region
    @region.setter
    def region(self, v): self._region = v

    @property
    def difficulty(self): return self._difficulty
    @difficulty.setter
    def difficulty(self, v): self._difficulty = v

    @property
    def days(self): return self._days
    @days.setter
    def days(self, v):
        iv = int(v)
        if iv <= 0: raise ValueError("Zilele trebuie să fie > 0.")
        self._days = iv

    @property
    def price(self): return self._price
    @price.setter
    def price(self, v):
        fv = float(v)
        if fv < 0: raise ValueError("Prețul nu poate fi negativ.")
        self._price = fv

    @property
    def description(self): return self._description
    @description.setter
    def description(self, v): self._description = v

    def to_dict(self):
        return {"id": self.id, "title": self.title, "region": self.region,
                "difficulty": self.difficulty, "days": self.days,
                "price": self.price, "description": self.description}

    def price_with_discount(self, pct: float):
        return round(self.price * (1.0 - float(pct)/100.0), 2)


class Post(Entity):
    def __init__(self, id, title, body):
        super().__init__(id); self._title = title; self._body = body
    @property
    def title(self): return self._title
    @title.setter
    def title(self, v): self._title = v
    @property
    def body(self): return self._body
    @body.setter
    def body(self, v): self._body = v
    def to_dict(self): return {"id": self.id, "title": self.title, "body": self.body}


class Testimonial(Entity):
    def __init__(self, id, author, rating, content):
        super().__init__(id)
        self._author = author; self._rating = int(rating); self._content = content
    @property
    def author(self): return self._author
    @author.setter
    def author(self, v): self._author = v
    @property
    def rating(self): return self._rating
    @rating.setter
    def rating(self, v):
        iv = int(v)
        if iv < 1 or iv > 5: raise ValueError("Ratingul trebuie 1..5.")
        self._rating = iv
    @property
    def content(self): return self._content
    @content.setter
    def content(self, v): self._content = v
    def to_dict(self): return {"id": self.id, "author": self.author, "rating": self.rating, "content": self.content}


class TeamMember(Entity):
    def __init__(self, id, name, role, experience_years=0, bio=None):
        super().__init__(id)
        self._name = name; self._role = role; self._experience_years = int(experience_years); self._bio = bio
    @property
    def name(self): return self._name
    @name.setter
    def name(self, v): self._name = v
    @property
    def role(self): return self._role
    @role.setter
    def role(self, v): self._role = v
    @property
    def experience_years(self): return self._experience_years
    @experience_years.setter
    def experience_years(self, v): self._experience_years = int(v)
    @property
    def bio(self): return self._bio
    @bio.setter
    def bio(self, v): self._bio = v
    def to_dict(self):
        return {"id": self.id, "name": self.name, "role": self.role,
                "experience_years": self.experience_years, "bio": self.bio}


class Collaboration(Entity):
    def __init__(self, id, partner, project_name, summary=None, link=None):
        super().__init__(id)
        self._partner = partner; self._project_name = project_name; self._summary = summary; self._link = link
    @property
    def partner(self): return self._partner
    @partner.setter
    def partner(self, v): self._partner = v
    @property
    def project_name(self): return self._project_name
    @project_name.setter
    def project_name(self, v): self._project_name = v
    @property
    def summary(self): return self._summary
    @summary.setter
    def summary(self, v): self._summary = v
    @property
    def link(self): return self._link
    @link.setter
    def link(self, v): self._link = v
    def to_dict(self):
        return {"id": self.id, "partner": self.partner, "project_name": self.project_name,
                "summary": self.summary, "link": self.link}


class ContactMessage(Entity):
    def __init__(self, id, name, email, message):
        super().__init__(id); self._name = name; self._email = email; self._message = message
    @property
    def name(self): return self._name
    @name.setter
    def name(self, v): self._name = v
    @property
    def email(self): return self._email
    @email.setter
    def email(self, v): self._email = v
    @property
    def message(self): return self._message
    @message.setter
    def message(self, v): self._message = v
    def to_dict(self): return {"id": self.id, "name": self.name, "email": self.email, "message": self.message}


class Subscriber(Entity):
    def __init__(self, id, email):
        super().__init__(id); self._email = email
    @property
    def email(self): return self._email
    @email.setter
    def email(self, v): self._email = v
    def to_dict(self): return {"id": self.id, "email": self.email}
