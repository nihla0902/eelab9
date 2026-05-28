from flask import Flask, request
import math

app = Flask(__name__)

# ======================================
# HOME PAGE
# ======================================

@app.route('/')
def home():

    return """

<html>

<head>

<title>Virtual Electrical Lab</title>

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial;
}

body{

background:
linear-gradient(
135deg,
#020617,
#0f172a,
#111827
);

height:100vh;
overflow:hidden;
color:white;
}

.sidebar{

position:fixed;

left:0;
top:0;

width:250px;
height:100%;

background:rgba(255,255,255,0.05);

backdrop-filter:blur(15px);

padding:30px;

border-right:1px solid rgba(255,255,255,0.1);

box-shadow:0px 0px 20px rgba(0,255,255,0.2);
}

.logo{

font-size:30px;
font-weight:bold;
color:cyan;

margin-bottom:50px;
}

.menu{

display:flex;
flex-direction:column;
gap:20px;
}

.menu a{

text-decoration:none;
}

.menu button{

width:100%;

padding:15px;

border:none;
border-radius:15px;

background:rgba(255,255,255,0.08);

color:white;

font-size:18px;

cursor:pointer;

transition:0.3s;
}

.menu button:hover{

background:cyan;
color:black;

transform:translateX(10px);

box-shadow:0px 0px 20px cyan;
}

.main{

margin-left:270px;
padding:50px;
}

.title{

font-size:55px;
font-weight:bold;

background:linear-gradient(to right, cyan, white);

-webkit-background-clip:text;
-webkit-text-fill-color:transparent;

margin-bottom:20px;
}

.subtitle{

font-size:22px;
color:#cbd5e1;

margin-bottom:40px;
}

.cards{

display:flex;
gap:30px;
flex-wrap:wrap;
}

.card{

width:300px;

padding:30px;

background:rgba(255,255,255,0.05);

border-radius:25px;

backdrop-filter:blur(15px);

border:1px solid rgba(255,255,255,0.1);

transition:0.4s;

box-shadow:0px 0px 20px rgba(0,255,255,0.1);
}

.card:hover{

transform:translateY(-10px);

box-shadow:0px 0px 30px cyan;
}

.card h2{

color:cyan;
margin-bottom:15px;
}

.card p{

color:#cbd5e1;
margin-bottom:20px;
}

.card button{

padding:12px 20px;

border:none;
border-radius:12px;

background:cyan;

color:black;

font-weight:bold;

cursor:pointer;
}

.card button:hover{

background:white;
}

</style>

</head>

<body>

<div class="sidebar">

<div class="logo">
⚡ EE LAB
</div>

<div class="menu">

<a href="/">
<button>🏠 Dashboard</button>
</a>

<a href="/ohm">
<button>⚡ Ohm Calculator</button>
</a>

<a href="/wave">
<button>📈 Waveform</button>
</a>

</div>

</div>

<div class="main">

<div class="title">
Virtual Electrical Lab
</div>

<div class="subtitle">
Futuristic Engineering Simulation Platform
</div>

<div class="cards">

<div class="card">

<h2>
⚡ Ohm's Law
</h2>

<p>
Calculate Voltage, Current and Resistance instantly.
</p>

<a href="/ohm">

<button>
Open Module
</button>

</a>

</div>

<div class="card">

<h2>
📈 AC Waveform
</h2>

<p>
Generate dynamic AC waveform using amplitude and frequency.
</p>

<a href="/wave">

<button>
Open Module
</button>

</a>

</div>

</div>

</div>

</body>

</html>

"""

# ======================================
# OHM'S LAW CALCULATOR
# ======================================

@app.route('/ohm')
def ohm():

    V = request.args.get("voltage")
    I = request.args.get("current")
    R = request.args.get("resistance")

    if V is None:

        return """

<html>

<head>

<style>

body{

background:
linear-gradient(
135deg,
#020617,
#0f172a,
#111827
);

font-family:Arial;
text-align:center;
padding-top:80px;
color:white;
}

.card{

width:500px;
margin:auto;

padding:35px;

background:rgba(255,255,255,0.05);

backdrop-filter:blur(15px);

border-radius:25px;

box-shadow:0px 0px 30px cyan;
}

input{

width:320px;

padding:15px;

margin:15px;

border:none;

border-radius:12px;

font-size:18px;

background:#e2e8f0;
}

button{

padding:15px 25px;

border:none;

border-radius:12px;

background:cyan;

font-size:18px;

font-weight:bold;

cursor:pointer;

transition:0.3s;
}

button:hover{

background:white;

box-shadow:0px 0px 20px cyan;
}

h1{
color:cyan;
margin-bottom:20px;
}

</style>

</head>

<body>

<div class="card">

<h1>⚡ Ohm's Law Calculator</h1>

<form>

<input type="text"
name="voltage"
placeholder="Voltage (V)">

<br>

<input type="text"
name="current"
placeholder="Current (I)">

<br>

<input type="text"
name="resistance"
placeholder="Resistance (R)">

<br><br>

<button type="submit">
Calculate
</button>

</form>

<br>

<a href="/">

<button>
⬅ Back To Home
</button>

</a>

</div>

</body>

</html>

"""

    result = ""

    try:

        if V == "":
            V = float(I) * float(R)
            result = f"⚡ Voltage = {V} Volts"

        elif I == "":
            I = float(V) / float(R)
            result = f"⚡ Current = {I} Amps"

        elif R == "":
            R = float(V) / float(I)
            result = f"⚡ Resistance = {R} Ohms"

        else:
            result = "❌ Leave one field empty."

    except:
        result = "❌ Invalid Input"

    return f"""

<html>

<head>

<style>

body{{

background:
linear-gradient(
135deg,
#020617,
#0f172a,
#111827
);

font-family:Arial;
text-align:center;
padding-top:100px;
color:white;
}}

.card{{

width:500px;
margin:auto;

padding:35px;

background:rgba(255,255,255,0.05);

backdrop-filter:blur(15px);

border-radius:25px;

box-shadow:0px 0px 30px cyan;
}}

button{{

padding:15px 25px;

border:none;

border-radius:12px;

background:cyan;

font-size:18px;

font-weight:bold;

cursor:pointer;
}}

button:hover{{

background:white;

box-shadow:0px 0px 20px cyan;
}}

h1{{
color:cyan;
}}

.result{{

font-size:28px;
margin-top:20px;
}}

</style>

</head>

<body>

<div class="card">

<h1>⚡ Result</h1>

<div class="result">
{result}
</div>

<br><br>

<a href="/ohm">

<button>
⬅ Back
</button>

</a>

</div>

</body>

</html>

"""

# ======================================
# DYNAMIC AC WAVEFORM
# ======================================

@app.route('/wave')
def wave():

    amplitude = request.args.get("amplitude")
    frequency = request.args.get("frequency")

    if amplitude is None:

        return """

<html>

<head>

<style>

body{
background:black;
text-align:center;
font-family:Arial;
color:white;
padding-top:50px;
}

.card{

width:500px;
margin:auto;

padding:30px;

background:#111827;

border-radius:25px;

box-shadow:0px 0px 30px cyan;
}

input{

width:300px;

padding:15px;

margin:15px;

border:none;

border-radius:12px;

font-size:18px;
}

button{

padding:15px 25px;

border:none;

border-radius:12px;

background:cyan;

font-size:18px;

font-weight:bold;

cursor:pointer;
}

button:hover{
background:white;
}

h1{
color:cyan;
}

</style>

</head>

<body>

<div class="card">

<h1>📈 Dynamic AC Waveform</h1>

<form>

<input type="text"
name="amplitude"
placeholder="Amplitude">

<br>

<input type="text"
name="frequency"
placeholder="Frequency">

<br><br>

<button type="submit">
Generate Wave
</button>

</form>

<br>

<a href="/">

<button>
⬅ Back To Home
</button>

</a>

</div>

</body>

</html>

"""

    amplitude = float(amplitude)
    frequency = float(frequency)

    points = ""

    for x in range(0,900):

        y = 150 + amplitude * math.sin(0.02 * frequency * x)

        points += f"{x},{y} "

    return f"""

<html>

<head>

<style>

body{{
background:black;
text-align:center;
font-family:Arial;
color:white;
padding-top:30px;
}}

h1{{
color:cyan;
}}

svg{{
background:#111827;

border-radius:20px;

box-shadow:0px 0px 30px cyan;
}}

.wave{{
fill:none;
stroke:cyan;
stroke-width:4;
}}

button{{

padding:15px 25px;

border:none;

border-radius:12px;

background:cyan;

font-size:18px;

font-weight:bold;

cursor:pointer;
}}

button:hover{{
background:white;
}}

.info{{
font-size:22px;
margin-bottom:20px;
}}

</style>

</head>

<body>

<h1>📈 Generated AC Waveform</h1>

<div class="info">

Amplitude = {amplitude}
<br>
Frequency = {frequency}

</div>

<svg width="900" height="300">

<polyline
class="wave"
points="{points}" />

</svg>

<br><br>

<a href="/wave">

<button>
⬅ Back
</button>

</a>

</body>

</html>

"""

# ======================================
# RUN SERVER
# ======================================

app.run(host='0.0.0.0', port=5000)
