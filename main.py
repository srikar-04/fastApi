from fastapi import FastAPI


app = FastAPI()

@app.get("/")
def baseRoute() :
    return "hello world"

print(type(app))