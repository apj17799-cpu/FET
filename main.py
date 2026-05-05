from fastapi import FastAPI,Request #for importing fast api
from fastapi.templating import Jinja2Templates #to link html templates to app.py
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os



app=FastAPI()

templates=Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")    

@app.get("/")
def home(req:Request):  #it is browser's request to ask for rendering templates
    return templates.TemplateResponse(request=req, name="py_file.html")
@app.get("/code")
def home(req:Request):  #it is browser's request to ask for rendering templates
    return templates.TemplateResponse(request=req, name="py_file.html")

@app.get("/list")
def list_code():
    files = os.listdir("static/code")
    return {"files": files}
