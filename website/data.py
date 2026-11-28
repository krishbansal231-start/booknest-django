"""Static catalogue used by the Home and Books pages (no database models needed)."""

CATEGORIES = [
    {"slug": "fiction", "name": "Fiction", "icon": "📖", "blurb": "Novels and short stories"},
    {"slug": "science", "name": "Science", "icon": "🔭", "blurb": "Ideas that explain the world"},
    {"slug": "history", "name": "History", "icon": "🏛️", "blurb": "Stories of how we got here"},
    {"slug": "kids", "name": "Kids", "icon": "🧸", "blurb": "Picture books and early readers"},
]

BOOKS = [
    {"slug": "monsoon-letters", "title": "Monsoon Letters", "author": "Meera Iyer", "category": "fiction",
     "price": 349, "rating": 4.6, "pages": 312, "color": "#0F5C5C",
     "blurb": "Two sisters exchange letters across a single rainy season and slowly rewrite their family history."},
    {"slug": "the-last-lighthouse", "title": "The Last Lighthouse", "author": "Arjun Rao", "category": "fiction",
     "price": 299, "rating": 4.3, "pages": 268, "color": "#8A3B12",
     "blurb": "A keeper on the Konkan coast guards a light that the world has forgotten."},
    {"slug": "small-things-big-sky", "title": "Small Things, Big Sky", "author": "Dr. Nisha Verma", "category": "science",
     "price": 425, "rating": 4.8, "pages": 354, "color": "#27407A",
     "blurb": "A friendly tour of physics using only objects you can find in a kitchen."},
    {"slug": "how-rivers-think", "title": "How Rivers Think", "author": "Kabir Sen", "category": "science",
     "price": 389, "rating": 4.4, "pages": 290, "color": "#2F6F3E",
     "blurb": "What the Ganga and the Godavari can teach us about water, cities and patience."},
    {"slug": "the-spice-maps", "title": "The Spice Maps", "author": "Farah Khan", "category": "history",
     "price": 475, "rating": 4.7, "pages": 402, "color": "#B5651D",
     "blurb": "Following pepper, cardamom and cloves along the trade routes that shaped three continents."},
    {"slug": "forts-of-the-deccan", "title": "Forts of the Deccan", "author": "Rohit Patil", "category": "history",
     "price": 399, "rating": 4.2, "pages": 336, "color": "#5B3A6B",
     "blurb": "A travelling historian visits twenty forts and the people who still live beside them."},
    {"slug": "tara-and-the-tiny-train", "title": "Tara and the Tiny Train", "author": "Ishita Bose", "category": "kids",
     "price": 199, "rating": 4.9, "pages": 40, "color": "#D9822B",
     "blurb": "A picture book about a very small train with a very big route."},
    {"slug": "counting-with-crows", "title": "Counting with Crows", "author": "Sameer Gupta", "category": "kids",
     "price": 229, "rating": 4.5, "pages": 36, "color": "#1D6E8C",
     "blurb": "Numbers one to twenty, taught by the cleverest birds in the neighbourhood."},
]


def get_book(slug):
    return next((b for b in BOOKS if b["slug"] == slug), None)


def get_category(slug):
    return next((c for c in CATEGORIES if c["slug"] == slug), None)
