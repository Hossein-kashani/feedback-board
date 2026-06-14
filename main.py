from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from fastapi import Form, Depends
from sqlalchemy.orm import Session

from fastapi.responses import RedirectResponse

import models
from database import get_db

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "submit.html",
        {"request": request}
    )
    
@app.post("/submit")
def submit_feedback(
    title: str = Form(...),
    message: str = Form(...),
    db: Session = Depends(get_db)
):

    feedback = models.Feedback(
        title=title,
        message=message
    )

    db.add(feedback)
    db.commit()

    return {"message": "saved"}

@app.get("/feedbacks", response_class=HTMLResponse)
def get_feedbacks(
    request: Request,
    db: Session = Depends(get_db)
):
    feedbacks = db.query(models.Feedback).all()

    return templates.TemplateResponse(
        "feedbacks.html",
        {
            "request": request,
            "feedbacks": feedbacks
        }
    )

@app.post("/update-status/{feedback_id}")
def update_status(
    feedback_id: int,
    status: str = Form(...),
    db: Session = Depends(get_db)
):

    feedback = db.query(models.Feedback).filter(
        models.Feedback.id == feedback_id
    ).first()

    if feedback:
        feedback.status = status
        db.commit()

    return RedirectResponse(url="/feedbacks", status_code=302)