from flask import Flask, request

app = Flask(__name__)


# =========================
# HOME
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
        * { box-sizing: border-box; }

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

        .button,
        .project-button {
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
        }

        .project-card p {
            color: #d1d5db;
            line-height: 1.5;
            min-height: 70px;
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

        <div class="projects">

            <h2 class="projects-title">
                My Projects 💻
            </h2>

            <div class="project-grid">

                <div class="project-card">
                    <h3>🐍 Python Calculator</h3>
                    <p>
                        A calculator made using Python.
                        It performs basic mathematical operations.
                    </p>
                    <a class="project-button" href="/calculator">
                        View Project →
                    </a>
                </div>

                <div class="project-card">
                    <h3>🎮 Python Game</h3>
                    <p>
                        A car game created while learning
                        Python and game development.
                    </p>
                    <a class="project-button" href="/game">
                        View Project →
                    </a>
                </div>

                <div class="project-card">
                    <h3>🌐 My Website</h3>
                    <p>
                        My personal website built using
                        Python, Flask, HTML and CSS.
                    </p>
                    <a class="project-button" href="/">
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
# CALCULATOR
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
            <p>Addition: <b>{addition}</b></p>
            <p>Subtraction: <b>{subtraction}</b></p>
            <p>Multiplication: <b>{multiplication}</b></p>
            <p>Division: <b>{division}</b></p>
        </div>
        """

    return f"""
<!DOCTYPE html>
<html>

<head>
    <title>Python Calculator - Ujjwal</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <style>
        * {{ box-sizing: border-box; }}

        body {{
            margin: 0;
            font-family: Arial;
            background: #111827;
            color: white;
            text-align: center;
        }}

        nav {{
            background: #1f2937;
            padding: 18px;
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
            font-weight: bold;
        }}

        .result {{
            margin-top: 25px;
            padding: 20px;
            background: #334155;
            border-radius: 15px;
            text-align: left;
        }}

        .back {{
            display: inline-block;
            margin-top: 20px;
            color: white;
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

    <p style="color:#60a5fa;">
        My First Python Project
    </p>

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
# CAR GAME
# =========================

@app.route("/game")
def game():

    return """
<!DOCTYPE html>
<html>

<head>

    <title>Ujjwal Car Game</title>

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <style>

        * {
            box-sizing: border-box;
            -webkit-tap-highlight-color: transparent;
        }

        body {
            margin: 0;
            background: #111827;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            user-select: none;
        }

        nav {
            background: #1f2937;
            padding: 18px;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin: 0 10px;
        }

        h1 {
            margin-top: 25px;
        }

        #score {
            font-size: 20px;
            color: #60a5fa;
            margin: 10px;
        }

        #game {
            position: relative;
            width: 360px;
            height: 550px;
            max-width: 95vw;
            margin: 20px auto;
            background: #374151;
            overflow: hidden;
            border: 4px solid white;
            border-radius: 15px;
        }

        .road-line {
            position: absolute;
            width: 6px;
            height: 70px;
            background: white;
            left: 50%;
            transform: translateX(-50%);
        }

        #car {
            position: absolute;
            width: 50px;
            height: 80px;
            background: #2196f3;
            border-radius: 10px;
            bottom: 20px;
            left: 155px;
        }

        #enemy {
            position: absolute;
            width: 50px;
            height: 80px;
            background: #ef4444;
            border-radius: 10px;
            top: -100px;
            left: 80px;
        }

        .window {
            position: absolute;
            width: 34px;
            height: 25px;
            background: #bfdbfe;
            left: 8px;
            top: 8px;
            border-radius: 5px;
        }

        .enemy-window {
            background: #fecaca;
        }

        .controls {
            display: flex;
            justify-content: center;
            gap: 20px;
            margin: 15px auto;
        }

        .control-button {
            width: 100px;
            height: 55px;
            border: none;
            border-radius: 15px;
            background: white;
            color: #111827;
            font-size: 25px;
            font-weight: bold;
            touch-action: manipulation;
        }

        .control-button:active {
            transform: scale(0.92);
        }

        .game-button {
            padding: 12px 22px;
            border: none;
            border-radius: 10px;
            background: white;
            color: #111827;
            font-weight: bold;
            margin: 5px;
        }

        #message {
            font-size: 20px;
            font-weight: bold;
            margin: 15px;
        }

        .back {
            display: inline-block;
            margin: 15px;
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

<h1>🚗 Ujjwal Car Game</h1>

<div id="score">
    Score: 0
</div>

<div id="game">

    <div class="road-line" style="top:20px;"></div>
    <div class="road-line" style="top:150px;"></div>
    <div class="road-line" style="top:280px;"></div>
    <div class="road-line" style="top:410px;"></div>

    <div id="car">
        <div class="window"></div>
    </div>

    <div id="enemy">
        <div class="window enemy-window"></div>
    </div>

</div>

<div id="message">
    Press Start Game 🚀
</div>

<button class="game-button" onclick="startGame()">
    Start Game 🚀
</button>

<button class="game-button" onclick="restartGame()">
    Restart 🔄
</button>

<!-- PHONE CONTROLS -->

<div class="controls">

    <button
        class="control-button"
        id="leftButton">
        ◀
    </button>

    <button
        class="control-button"
        id="rightButton">
        ▶
    </button>

</div>

<p style="color:#9ca3af;">
    PC: Use ← → keys &nbsp; | &nbsp; Phone: Tap buttons
</p>

<a class="back" href="/">
    ← Back to Home
</a>


<script>

const car = document.getElementById("car");
const enemy = document.getElementById("enemy");
const scoreText = document.getElementById("score");
const message = document.getElementById("message");

const leftButton = document.getElementById("leftButton");
const rightButton = document.getElementById("rightButton");

let carX = 155;
let enemyX = 80;
let enemyY = -100;

let score = 0;
let speed = 5;
let gameRunning = false;
let gameLoop;


function startGame() {

    if (gameRunning) {
        return;
    }

    gameRunning = true;

    message.innerText = "Avoid the red car! 🚗";

    gameLoop = setInterval(updateGame, 30);
}


function restartGame() {

    clearInterval(gameLoop);

    carX = 155;
    enemyX = Math.floor(Math.random() * 310);
    enemyY = -100;

    score = 0;
    speed = 5;
    gameRunning = false;

    car.style.left = carX + "px";
    enemy.style.left = enemyX + "px";
    enemy.style.top = enemyY + "px";

    scoreText.innerText = "Score: 0";

    message.innerText = "Press Start Game 🚀";
}


function moveLeft() {

    if (!gameRunning) {
        return;
    }

    carX -= 20;

    if (carX < 0) {
        carX = 0;
    }

    car.style.left = carX + "px";
}


function moveRight() {

    if (!gameRunning) {
        return;
    }

    carX += 20;

    if (carX > 310) {
        carX = 310;
    }

    car.style.left = carX + "px";
}


/* PC KEYBOARD */

document.addEventListener("keydown", function(event) {

    if (event.key === "ArrowLeft") {
        moveLeft();
    }

    if (event.key === "ArrowRight") {
        moveRight();
    }

});


/* PHONE TOUCH */

leftButton.addEventListener("touchstart", function(event) {

    event.preventDefault();
    moveLeft();

});


rightButton.addEventListener("touchstart", function(event) {

    event.preventDefault();
    moveRight();

});


/* MOUSE CLICK ALSO WORKS */

leftButton.addEventListener("click", moveLeft);
rightButton.addEventListener("click", moveRight);


function updateGame() {

    enemyY += speed;

    enemy.style.top = enemyY + "px";


    if (enemyY > 550) {

        enemyY = -100;

        enemyX = Math.floor(Math.random() * 310);

        enemy.style.left = enemyX + "px";

        score++;

        scoreText.innerText = "Score: " + score;


        if (score % 5 === 0) {
            speed++;
        }

    }


    let carLeft = carX;
    let carRight = carX + 50;

    let carTop = 450;
    let carBottom = 530;

    let enemyLeft = enemyX;
    let enemyRight = enemyX + 50;

    let enemyTop = enemyY;
    let enemyBottom = enemyY + 80;


    if (
        carLeft < enemyRight &&
        carRight > enemyLeft &&
        carTop < enemyBottom &&
        carBottom > enemyTop
    ) {

        clearInterval(gameLoop);

        gameRunning = false;

        message.innerText =
            "💥 Game Over! Score: " + score;
    }

}

</script>

</body>

</html>
"""


# =========================
# ABOUT
# =========================

@app.route("/about")
def about():

    return """
<!DOCTYPE html>
<html>

<head>

    <title>About Me - Ujjwal</title>

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <style>

        body {
            margin: 0;
            font-family: Arial;
            background: #0f172a;
            color: white;
            text-align: center;
        }

        nav {
            background: #1e293b;
            padding: 18px;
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
            background: #1e293b;
            border-radius: 20px;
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
# CONTACT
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

<p>Your message has been received.</p>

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

    <meta name="viewport"
          content="width=device-width, initial-scale=1.0">

    <style>

        body {
            margin: 0;
            font-family: Arial;
            background: #111827;
            color: white;
        }

        nav {
            background: #1f2937;
            padding: 18px;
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
        }

        button {
            width: 100%;
            padding: 14px;
            border: none;
            border-radius: 10px;
            background: white;
            color: #111827;
            font-weight: bold;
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
            text-align: center;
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
# START FLASK
# =========================

if __name__ == "__main__":
    app.run(debug=True)