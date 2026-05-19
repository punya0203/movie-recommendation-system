from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)

app.secret_key = "movie_secret"

# ======================
# USERS
# ======================

users = {}

# ======================
# FAVORITES & RATINGS
# ======================

favorites = {}
ratings = {}

# ======================
# MOVIES
# ======================

movies = [

    # ================= SCI-FI =================

    {
        "title": "Interstellar",
        "genre": "scifi",
        "rating": "⭐ 4.8",
        "img":
        "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Inception",
        "genre": "scifi",
        "rating": "⭐ 4.9",
        "img":
        "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Doctor Strange",
        "genre": "scifi",
        "rating": "⭐ 4.7",
        "img":
        "https://images.unsplash.com/photo-1478720568477-152d9b164e26?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Gravity",
        "genre": "scifi",
        "rating": "⭐ 4.6",
        "img":
        "https://images.unsplash.com/photo-1518929458119-e5bf444c30f4?q=80&w=800&auto=format&fit=crop"
    },

    # ================= LOVE =================

    {
        "title": "Titanic",
        "genre": "love",
        "rating": "⭐ 4.7",
        "img":
        "https://images.unsplash.com/photo-1517604931442-7e0c8ed2963c?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "The Notebook",
        "genre": "love",
        "rating": "⭐ 4.6",
        "img":
        "https://images.unsplash.com/photo-1489599849927-2ee91cede3ba?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "La La Land",
        "genre": "love",
        "rating": "⭐ 4.7",
        "img":
        "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Me Before You",
        "genre": "love",
        "rating": "⭐ 4.5",
        "img":
        "https://images.unsplash.com/photo-1517604931442-7e0c8ed2963c?q=80&w=800&auto=format&fit=crop"
    },

    # ================= ACTION =================

    {
        "title": "Avengers",
        "genre": "action",
        "rating": "⭐ 4.9",
        "img":
        "https://images.unsplash.com/photo-1478720568477-152d9b164e26?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Batman",
        "genre": "action",
        "rating": "⭐ 4.6",
        "img":
        "https://images.unsplash.com/photo-1513106580091-1d82408b8cd6?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Spider Man",
        "genre": "action",
        "rating": "⭐ 4.8",
        "img":
        "https://images.unsplash.com/photo-1536440136628-849c177e76a1?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "John Wick",
        "genre": "action",
        "rating": "⭐ 4.9",
        "img":
        "https://images.unsplash.com/photo-1485846234645-a62644f84728?q=80&w=800&auto=format&fit=crop"
    },

    # ================= OTHER =================

    {
        "title": "Avatar",
        "genre": "fantasy",
        "rating": "⭐ 4.7",
        "img":
        "https://images.unsplash.com/photo-1518929458119-e5bf444c30f4?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Frozen",
        "genre": "animation",
        "rating": "⭐ 4.5",
        "img":
        "https://images.unsplash.com/photo-1485846234645-a62644f84728?q=80&w=800&auto=format&fit=crop"
    },

    {
        "title": "Joker",
        "genre": "thriller",
        "rating": "⭐ 4.8",
        "img":
        "https://images.unsplash.com/photo-1536440136628-849c177e76a1?q=80&w=800&auto=format&fit=crop"
    }

]

# ======================
# LOGIN
# ======================

@app.route("/", methods=["GET", "POST"])

def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:

            session["user"] = username

            return redirect("/home")

        else:

            return render_template(
                "login.html",
                error="Invalid Username or Password"
            )

    return render_template("login.html")

# ======================
# SIGNUP
# ======================

@app.route("/signup", methods=["GET", "POST"])

def signup():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        users[username] = password

        return redirect("/")

    return render_template("signup.html")

# ======================
# HOME
# ======================

@app.route("/home", methods=["GET", "POST"])

def home():

    if "user" not in session:

        return redirect("/")

    filtered_movies = movies

    if request.method == "POST":

        search = request.form["search"].lower()

        filtered_movies = [

            movie for movie in movies

            if search in movie["genre"].lower()

            or search in movie["title"].lower()

        ]

    return render_template(

        "index.html",

        movies=filtered_movies,

        user=session["user"],

        favorites=favorites,

        ratings=ratings

    )

# ======================
# ADD FAVORITE
# ======================

@app.route("/favorite/<movie>")

def favorite(movie):

    user = session["user"]

    if user not in favorites:

        favorites[user] = []

    if movie not in favorites[user]:

        favorites[user].append(movie)

    return redirect("/home")

# ======================
# REMOVE FAVORITE
# ======================

@app.route("/remove_favorite/<movie>")

def remove_favorite(movie):

    user = session["user"]

    if user in favorites:

        if movie in favorites[user]:

            favorites[user].remove(movie)

    return redirect("/home")

# ======================
# RATINGS
# ======================

@app.route("/rate/<movie>/<value>")

def rate(movie, value):

    user = session["user"]

    if user not in ratings:

        ratings[user] = {}

    ratings[user][movie] = value

    return redirect("/home")

# ======================
# LOGOUT
# ======================

@app.route("/logout")

def logout():

    session.pop("user", None)

    return redirect("/")

# ======================
# RUN APP
# ======================

if __name__ == "__main__":

    app.run(debug=True)