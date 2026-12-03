from fastapi import FastAPI

app=FastAPI(
    title="TaskManager API",
    description ="Task Management System Backend ",
    version="1.0.0"
)

@app.get("/")
def home():
    return{
        "message":"Welcome to the TaskManager API",
        "status":"Running"
    }
    
    
    
@app.get("/health")
def health_check():
    return {
        "status" : "healthy"
    }



    
@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "message": "MySQL connected successfully",
        "status": "Connected"
    }