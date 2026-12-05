from flask import Flask, request

app = Flask(__name__)


# =========================
# HOME PAGE
# =========================

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Ujjwal's Website</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <style>
            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #111827;
                color: white;
                text-align: center;
            }

            nav {
                background: #1f2937;
                padding: 18px 10px;
            }

            nav a {
                color: white;
                text-decoration: none;
                margin: 0 10px;
                font-size: 17px;
            }

            .hero {
                padding: 45px 15px;
            }

            .profile-card {
                max-width: 900px;
                margin: 25px auto;
                padding: 30px 20px;
                background: #1e293b;
                border-radius: 25px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.35);
            }

            .profile {
                width: 180px;
                height: 180px;
                object-fit: cover;
                border-radius: 50%;
                border: 5px solid white;
            }

            h1 {
                font-size: clamp(32px, 8vw, 48px);
            }

            .intro {
                color: #60a5fa;
                font-size: 19px;
            }

            .description {
                color: #d1d5db;
                line-height: 1.6;
            }

            .button {
                display: inline-block;
                margin-top: 20px;
                padding: 13px 25px;
                background: white;
                color: #111827;
                text-decoration: none;
                border-radius: 10px;
                font-weight: bold;
            }

            .projects {
                margin-top: 50px;
            }

            .projects-title {
                font-size: 30px;
            }

            .project-grid {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 18px;
                margin-top: 25px;
            }

            .project-card {
                background: #334155;
                padding: 22px;
                border-radius: 18px;
                text-align: left;
                border: 1px solid #475569;
                transition: 0.3s;
            }

            .project-card:hover {
                transform: translateY(-8px);
                background: #3f4d63;
                box-shadow: 0 12px 25px rgba(0,0,0,0.3);
            }

            .project-card h3 {
                margin-top: 0;
            }

            .project-card p {
                color: #d1d5db;
                line-height: 1.5;
                min-height: 65px;
            }

            .project-button {
                display: inline-block;
                padding: 10px 15px;
                background: white;
                color: #111827;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
            }

            @media (max-width: 700px) {
                .project-grid {
                    grid-template-columns: 1fr;
                }

                nav a {
                    font-size: 15px;
                    margin: 0 6px;
                }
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

            <div class="profile-card">

                <img src="/static/photo.jpeg" class="profile">

                <h2>Hi, I'm Ujjwal 👋</h2>

                <div class="intro">
                    Python Learner & Web Developer
                </div>

                <p class="description">
                    I am learning Python programming and
                    building my own websites and projects.
                </p>

                <a class="button" href="/about">
                    Know More
                </a>


                <!-- PROJECTS -->

                <div class="projects">

                    <h2 class="projects-title">
                        My Projects 💻
                    </h2>

                    <div class="project-grid">


                        <!-- CALCULATOR -->

                        <div class="project-card">

                            <h3>🐍 Python Calculator</h3>

                            <p>
                                A simple calculator made using
                                Python. It performs addition,
                                subtraction, multiplication and division.
                            </p>

                            <a
                                class="project-button"
                                href="/calculator"
                            >
                                View Project →
                            </a>

                        </div>


                        <!-- GAME -->

                        <div class="project-card">

                            <h3>🎮 Python Game</h3>

                            <p>
                                A Python game project created while
                                learning game development.
                            </p>

                            <a
                                class="project-button"
                                href="/game"
                            >
                                View Project →
                            </a>

                        </div>


                        <!-- WEBSITE -->

                        <div class="project-card">

                            <h3>🌐 My Website</h3>

                            <p>
                                My personal website built using
                                Python, Flask, HTML and CSS.
                            </p>

                            <a
                                class="project-button"
                                href="/"
                            >
                                View Project →
                            </a>

                        </div>

                    </div>

                </div>

            </div>

        </div>

    </body>
    </html>
    """


# =========================
# WORKING CALCULATOR
# =========================

@app.route("/calculator", methods=["GET", "POST"])
def calculator():

    result = ""

    if request.method == "POST":

        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])

        addition = num1 + num2
        subtraction = num1 - num2
        multiplication = num1 * num2

        if num2 == 0:
            division = "Cannot divide by zero"
        else:
            division = num1 / num2

        result = f"""
        <div class="result">

            <h2>Results 📊</h2>

            <p>
                Addition: <b>{addition}</b>
            </p>

            <p>
                Subtraction: <b>{subtraction}</b>
            </p>

            <p>
                Multiplication: <b>{multiplication}</b>
            </p>

            <p>
                Division: <b>{division}</b>
            </p>

        </div>
        """


    return f"""
    <!DOCTYPE html>
    <html>

    <head>

        <title>Python Calculator - Ujjwal</title>

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <style>

            * {{
                box-sizing: border-box;
            }}

            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: #111827;
                color: white;
                text-align: center;
            }}

            nav {{
                background: #1f2937;
                padding: 18px 10px;
            }}

            nav a {{
                color: white;
                text-decoration: none;
                margin: 0 10px;
            }}

            .calculator {{
                max-width: 500px;
                margin: 50px auto;
                padding: 30px 25px;
                background: #1e293b;
                border-radius: 20px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            }}

            h1 {{
                font-size: 34px;
            }}

            .subtitle {{
                color: #60a5fa;
                margin-bottom: 25px;
            }}

            input {{
                width: 100%;
                padding: 14px;
                margin: 8px 0;
                border: none;
                border-radius: 10px;
                font-size: 16px;
            }}

            button {{
                width: 100%;
                padding: 14px;
                margin-top: 15px;
                border: none;
                border-radius: 10px;
                background: white;
                color: #111827;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
            }}

            button:hover {{
                background: #e5e7eb;
            }}

            .result {{
                margin-top: 25px;
                padding: 20px;
                background: #334155;
                border-radius: 15px;
                text-align: left;
            }}

            .result h2 {{
                text-align: center;
            }}

            .result p {{
                font-size: 17px;
                margin: 12px 0;
            }}

            .back {{
                display: inline-block;
                margin-top: 20px;
                color: white;
                text-decoration: none;
            }}

        </style>

    </head>

    <body>

        <nav>
            <a href="/">Home</a>
            <a href="/about">About</a>
            <a href="/contact">Contact</a>
        </nav>

        <div class="calculator">

            <h1>🐍 Python Calculator</h1>

            <div class="subtitle">
                My First Python Project
            </div>

            <form method="POST">

                <input
                    type="number"
                    step="any"
                    name="num1"
                    placeholder="Enter first number"
                    required
                >

                <input
                    type="number"
                    step="any"
                    name="num2"
                    placeholder="Enter second number"
                    required
                >

                <button type="submit">
                    Calculate 🚀
                </button>

            </form>

            {result}

            <a class="back" href="/">
                ← Back to Home
            </a>

        </div>

    </body>

    </html>
    """


# =========================
# GAME PAGE
# =========================

@app.route("/game")
def game():

    return """
    <!DOCTYPE html>
    <html>

    <head>

        <title>Python Game - Ujjwal</title>

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <style>

            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #111827;
                color: white;
                text-align: center;
            }

            .box {
                max-width: 600px;
                margin: 80px auto;
                padding: 35px 25px;
                background: #1e293b;
                border-radius: 20px;
            }

            h1 {
                font-size: 35px;
            }

            p {
                color: #d1d5db;
                line-height: 1.6;
            }

            .back {
                display: inline-block;
                margin-top: 20px;
                padding: 12px 22px;
                background: white;
                color: #111827;
                text-decoration: none;
                border-radius: 10px;
                font-weight: bold;
            }

        </style>

    </head>

    <body>

        <div class="box">

            <h1>🎮 Python Game</h1>

            <p>
                This is my Python game project.
            </p>

            <p>
                I am learning game development step by step.
            </p>

            <a class="back" href="/">
                ← Back to Home
            </a>

        </div>

    </body>

    </html>
    """


# =========================
# ABOUT PAGE
# =========================

@app.route("/about")
def about():

    return """
    <!DOCTYPE html>
    <html>

    <head>

        <title>About Me - Ujjwal</title>

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <style>

            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #0f172a;
                color: white;
            }

            nav {
                background: #1e293b;
                padding: 18px 10px;
                text-align: center;
            }

            nav a {
                color: white;
                text-decoration: none;
                margin: 0 10px;
            }

            .about {
                max-width: 800px;
                margin: 50px auto;
                padding: 35px 25px;
                text-align: center;
                background: #1e293b;
                border-radius: 20px;
            }

            h1 {
                font-size: 42px;
            }

            .subtitle {
                color: #60a5fa;
                font-size: 21px;
            }

            p {
                font-size: 18px;
                line-height: 1.7;
                color: #d1d5db;
            }

            .skill {
                display: inline-block;
                background: #334155;
                padding: 10px 16px;
                margin: 6px;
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

            <div>

                <span class="skill">🐍 Python</span>
                <span class="skill">🌐 Web Development</span>
                <span class="skill">💻 Coding</span>
                <span class="skill">🎮 Game Development</span>

            </div>

            <a class="home" href="/">
                ← Back to Home
            </a>

        </div>

    </body>

    </html>
    """


# =========================
# CONTACT PAGE
# =========================

@app.route("/contact", methods=["GET", "POST"])
def contact():

    if request.method == "POST":

        name = request.form.get("name")

        return f"""
        <!DOCTYPE html>
        <html>

        <head>

            <title>Message Sent</title>

            <meta
                name="viewport"
                content="width=device-width, initial-scale=1.0"
            >

        </head>

        <body style="
            margin:0;
            font-family:Arial;
            background:#111827;
            color:white;
            text-align:center;
            padding:80px 20px;
        ">

            <h1>Message Sent! ✅</h1>

            <p>Thank you, {name}!</p>

            <p>
                Your message has been received.
            </p>

            <a href="/" style="color:white;">
                ← Back to Home
            </a>

        </body>

        </html>
        """


    return """
    <!DOCTYPE html>
    <html>

    <head>

        <title>Contact - Ujjwal</title>

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <style>

            * {
                box-sizing: border-box;
            }

            body {
                margin: 0;
                font-family: Arial, sans-serif;
                background: #111827;
                color: white;
            }

            nav {
                background: #1f2937;
                padding: 18px 10px;
                text-align: center;
            }

            nav a {
                color: white;
                text-decoration: none;
                margin: 0 10px;
            }

            .contact {
                max-width: 500px;
                margin: 50px auto;
                padding: 30px 20px;
                background: #1e293b;
                border-radius: 20px;
            }

            h1 {
                font-size: 36px;
                text-align: center;
            }

            input,
            textarea {
                width: 100%;
                padding: 14px;
                margin: 8px 0;
                border: none;
                border-radius: 10px;
                font-size: 16px;
            }

            textarea {
                height: 130px;
                resize: none;
            }

            button {
                width: 100%;
                padding: 14px;
                margin-top: 10px;
                border: none;
                border-radius: 10px;
                background: white;
                color: #111827;
                font-size: 16px;
                font-weight: bold;
                cursor: pointer;
            }

            .social {
                margin-top: 25px;
            }

            .social a {
                display: block;
                margin: 12px 0;
                padding: 15px;
                color: white;
                text-decoration: none;
                border-radius: 12px;
                font-weight: bold;
            }

            .email {
                background: #2563eb;
            }

            .instagram {
                background: linear-gradient(
                    45deg,
                    #f58529,
                    #dd2a7b,
                    #8134af
                );
            }

            .home {
                display: block;
                margin-top: 20px;
                text-align: center;
                color: white;
            }

        </style>

    </head>

    <body>

        <nav>
            <a href="/">Home</a>
            <a href="/about">About</a>
            <a href="/contact">Contact</a>
        </nav>

        <div class="contact">

            <h1>Contact Me 📩</h1>

            <form method="POST">

                <input
                    type="text"
                    name="name"
                    placeholder="Your Name"
                    required
                >

                <input
                    type="email"
                    name="email"
                    placeholder="Your Email"
                    required
                >

                <textarea
                    name="message"
                    placeholder="Your Message"
                    required
                ></textarea>

                <button type="submit">
                    Send Message 🚀
                </button>

            </form>

            <div class="social">

                <a
                    class="email"
                    href="mailto:ujjwal915598@gmail.com"
                >
                    📧 Email Me
                </a>

                <a
                    class="instagram"
                    href="https://www.instagram.com/its__ujjwal__royalzzz__457/"
                    target="_blank"
                >
                    📸 Instagram
                </a>

            </div>

            <a class="home" href="/">
                ← Back to Home
            </a>

        </div>

    </body>

    </html>
    """


# =========================
# RUN APP
# =========================

if __name__ == "__main__":
    app.run(debug=True)