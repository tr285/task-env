from models import Observation

class GridEnv:

    def __init__(self):
        self.reset()

    def reset(self):
        self.grid_size = 5
        self.agent = [0, 0]
        self.goal = [4, 4]
        self.steps = 0
        return self.state()

    def state(self):
        return Observation(
            agent_pos=self.agent,
            goal_pos=self.goal,
            grid_size=self.grid_size,
            steps=self.steps
        )

    def step(self, action):
        move = action.move

        if move == "up":
            self.agent[0] = max(0, self.agent[0] - 1)
        elif move == "down":
            self.agent[0] = min(4, self.agent[0] + 1)
        elif move == "left":
            self.agent[1] = max(0, self.agent[1] - 1)
        elif move == "right":
            self.agent[1] = min(4, self.agent[1] + 1)

        self.steps += 1

        reward = -1
        done = False

        if self.agent == self.goal:
            reward = 10
            done = True

        return self.state(), reward, done, {}