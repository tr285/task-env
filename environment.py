from fastapi import FastAPI
from pydantic import BaseModel
from environment import GridEnv

app = FastAPI()

env = GridEnv()

class StepRequest(BaseModel):
    move: str

@app.get("/")
def home():
    return {"message": "OpenEnv API running"}

# ✅ CRITICAL FIX
@app.post("/reset")
def reset():
    global env
    env = GridEnv()
    state = env.reset()

    return {
        "observation": state.model_dump()   # MUST be wrapped
    }

# ✅ CRITICAL FIX
@app.post("/step")
def step(action: StepRequest):
    state, reward, done, _ = env.step(action)

    return {
        "observation": state.model_dump(),
        "reward": reward,
        "done": done
    }

@app.get("/state")
def state():
    return env.state().model_dump()
