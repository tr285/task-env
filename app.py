from fastapi import FastAPI
from pydantic import BaseModel
from environment import GridEnv

app = FastAPI()

env = GridEnv()

class StepRequest(BaseModel):
    move: str

@app.get("/")
def home():
    return {"message": "OpenEnv API running 🚀"}

@app.post("/reset")
def reset():
    global env
    env = GridEnv()
    return env.reset().model_dump()

@app.post("/step")
def step(action: StepRequest):
    state, reward, done, _ = env.step(action)
    return {
        "observation": state.model_dump(),  # IMPORTANT
        "reward": reward,
        "done": done
    }

@app.get("/state")
def state():
    return env.state().model_dump()