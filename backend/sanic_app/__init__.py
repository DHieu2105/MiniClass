import asyncio
from email.mime import message

from sanic import Sanic
from sanic.response import json

app = Sanic("MiniClass")

@app.route("/")
async def home(request):
    return json({"message": "Welcome to MiniClass!"})

@app.route("/health")
async def health(request):
    return json({"status": "ok"})


@app.get("/hello/<name>")
async def hello(request, name):
    return json({"message": f"Hello, {name}!"})

@app.get("/calculate/<num1:int>/<num2:int>")
async def calculate(request, num1, num2):

    if num2 == 0:
        return json({
            "message": "Cannot divide by zero"
        }, status=400)

    return json({
        "sum": num1 + num2,
        "sub": num1 - num2,
        "mul": num1 * num2,
        "div": num1 / num2
    })

async def get_user():
    await asyncio.sleep(2)
    return "Hieu"


async def get_gpa():
    await asyncio.sleep(1)
    return 3.85


async def get_balance():
    await asyncio.sleep(3)
    return 5000000


@app.get("/dashboard")
async def dashboard(request):
    name, gpa, balance = await asyncio.gather(get_user(), get_gpa(), get_balance())

    return json({"name": name, "gpa": gpa, "balance": balance})


@app.get("/search")
async def search(request):

    name = request.args.get("name")
    age = request.args.get("age")

    return json({
        "name": name,
        "age": age
    })

@app.get("/students")
async def create_student(request):
    data = request.json

    if not isinstance(data, dict):
        return json({"message": "Invalid data format"}, status=400)

    name = data.get("name")
    age = data.get("age")

    if not name or not age:
        return json({"message": "Missing name or age"}, status=400)

    return json({
        "message": "Student created successfully",
        "student": {
            "name": name,
            "age": age
        }
    }, status=201)