from fastapi import FastAPI
from pydantic import BaseModel, Field
from .router import route_query
app=FastAPI(title="CascadeIQ API",version="0.1.0")
class RouteRequest(BaseModel):
    query: str=Field(min_length=3,max_length=2000)
    threshold: float=Field(default=0.78,ge=0.0,le=1.0)
@app.get("/health")
def health():
    return {"status":"ok","classifier":"keyword-demo"}
@app.post("/route")
def route(request: RouteRequest):
    return route_query(request.query,request.threshold)
