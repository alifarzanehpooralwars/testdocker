from fastapi import FastAPI

app = FastAPI(title="ex-fastapi-simple")

@app.get("/")
def hello_root():
    return {"message": "Hello World! You are in root. Try /docs."}


@app.get("/sum")
def summ_numbers(a: float, b: float):
    return {"sum": f"{a} + {b} = {a + b}"}



