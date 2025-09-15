from typing import List, Optional
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Form API")

# -------- CORS (若前端和後端不同來源才需要) --------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],          # 允許所有來源
    allow_credentials=False,      # 搭配 "*" 要設 False
    allow_methods=["*"],
    allow_headers=["*"],
)
# ---------------------------------------------------

templates = Jinja2Templates(directory="templates")

@app.post("/submitForm", response_class=HTMLResponse)
async def submit_form(
    request: Request,  # 一定要加，TemplateResponse 需要
    fullname: str = Form(...),
    email: str = Form(...),
    url: str = Form(...),
    date: str = Form(...),
    color: str = Form(...),
    department: str = Form(...),
    likes: Optional[List[str]] = Form(None),
    interest: Optional[str] = Form(None),
):
    likes = likes or []
    return templates.TemplateResponse(
        "submit_result.html",
        {
            "request": request,
            "fullname": fullname,
            "email": email,
            "url": url,
            "date": date,
            "color": color,
            "department": department,
            "likes": likes,
            "interest": interest,
        },
    )
