def grade_easy(env):
    return 1.0 if env.agent == env.goal else 0.0

def grade_medium(env):
    return max(0.0, 1 - env.steps / 20)

def grade_hard(env):
    return 1.0 if env.agent == env.goal and env.steps < 10 else 0.0