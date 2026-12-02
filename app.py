from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Ujjwal's Website</title>

        <style>
            body {
                margin: 0;
                font-family: Arial;
                background: #111827;
                color: white;
                text-align: center;
            }

            nav {
                background: #1f2937;
                padding: 20px;
            }

            nav a {
                color: white;
                text-decoration: none;
                margin: 20px;
                font-size: 18px;
            }

            .hero {
                padding: 80px 20px;
            }

            h1 {
                font-size: 50px;
            }

            p {
                font-size: 20px;
            }

            .profile {
                width: 250px;
                height: 250px;
                object-fit: cover;
                border-radius: 20px;
                margin: 20px;
            }

            .button {
                display: inline-block;
                margin-top: 20px;
                padding: 15px 30px;
                background: white;
                color: #111827;
                text-decoration: none;
                border-radius: 10px;
                font-weight: bold;
            }
        </style>
    </head>

    <body>

        <nav>
            <a href="/">Home</a>
            <a href="/about">About</a>
            <a href="/contact">Contact</a>
        </nav>

        <div class="hero">
            <h1>Welcome to Ujjwal's Website 🚀</h1>

            <img src="/static/photo.jpeg" class="profile">

            <p>I am learning Python Web Development.</p>

            <a class="button" href="/about">Know More</a>
        </div>

    </body>
    </html>
    """


@app.route("/about")
def about():
    return """
    <html>
    <head>
        <title>About - Ujjwal</title>
    </head>

    <body style="text-align:center; font-family:Arial; background:#111827; color:white; padding-top:100px;">

        <h1>About Me</h1>
        <p>Hi! I am Ujjwal.</p>

        <a href="/" style="color:white;">Go Home</a>

    </body>
    </html>
    """


@app.route("/contact")
def contact():
    return """
    <html>
    <head>
        <title>Contact - Ujjwal</title>
    </head>

    <body style="text-align:center; font-family:Arial; background:#111827; color:white; padding-top:100px;">

        <h1>Contact</h1>
        <p>Welcome to my contact page.</p>

        <a href="/" style="color:white;">Go Home</a>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)