from fastapi import FastAPI


app = FastAPI()

@app.get("/")
def baseRoute() :
    return "hello world"

# BUILDING SMALL HOSPITAL MANAGEMENT SERVICE
# /create-patient
# /view-all
# /view/{patient_id}
# /update/{patient_id}
# /delete/{patient_id}

print(type(app))