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
                font-family: Arial, sans-serif;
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
        <title>About Me - Ujjwal</title>

        <style>
            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #0f172a;
                color: white;
            }

            nav {
                background: #1e293b;
                padding: 20px;
                text-align: center;
            }

            nav a {
                color: white;
                text-decoration: none;
                margin: 20px;
                font-size: 18px;
            }

            .about {
                max-width: 800px;
                margin: 70px auto;
                padding: 40px;
                text-align: center;
                background: #1e293b;
                border-radius: 20px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            }

            h1 {
                font-size: 45px;
                margin-bottom: 10px;
            }

            .subtitle {
                color: #60a5fa;
                font-size: 22px;
            }

            p {
                font-size: 18px;
                line-height: 1.7;
                color: #d1d5db;
            }

            .skills {
                margin-top: 30px;
            }

            .skill {
                display: inline-block;
                background: #334155;
                padding: 10px 18px;
                margin: 7px;
                border-radius: 20px;
            }

            .home {
                display: inline-block;
                margin-top: 25px;
                padding: 12px 25px;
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

        <div class="about">

            <h1>About Me 👋</h1>

            <div class="subtitle">
                Hi, I'm Ujjwal
            </div>

            <p>
                Welcome to my website!
                I am a student who is learning Python programming
                and Web Development.
            </p>

            <p>
                I enjoy creating projects, learning new technology,
                and improving my coding skills step by step.
            </p>

            <div class="skills">
                <span class="skill">🐍 Python</span>
                <span class="skill">🌐 Web Development</span>
                <span class="skill">💻 Coding</span>
                <span class="skill">🎮 Game Development</span>
            </div>

            <a class="home" href="/">← Back to Home</a>

        </div>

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