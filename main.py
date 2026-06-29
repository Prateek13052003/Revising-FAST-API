from fastapi import FastAPI
app=FastAPI()


@app.get("/")
def home():
    return{"message":"Hello Prateek here"}



@app.get("/about")
def about():
    return{"message":"welcome to the about section"}


@app.get("/contact")
def contact():
    return {"message: 8529113709"}


@app.post("/user")
def usermaking():
    return{"User: human created successfully"}


