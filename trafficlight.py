from traffic_env import TrafficEnvironment
from q_learning_agent import QLearningAgent

env = TrafficEnvironment()
agent = QLearningAgent()

episodes = 100

for episode in range(episodes):

    state = env.reset()

    total_reward = 0

    done = False

    while not done:

        action = agent.choose_action(state)

        next_state, reward, done = env.step(action)

        agent.learn(state, action, reward, next_state)

        state = next_state

        total_reward += reward

    print(f"Episode {episode + 1}: Total Reward = {total_reward}")

print("\nTraining Complete!")
print(f"Q-table size: {len(agent.q_table)}")