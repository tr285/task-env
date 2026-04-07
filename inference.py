from environment import GridEnv
from models import Action
from tasks import grade_easy, grade_medium, grade_hard

env = GridEnv()
state = env.reset()

moves = ["right", "down"]

for i in range(20):
    action = Action(move=moves[i % 2])
    state, reward, done, _ = env.step(action)
    if done:
        break

print("Easy:", grade_easy(env))
print("Medium:", grade_medium(env))
print("Hard:", grade_hard(env))