import matplotlib.pyplot as plt

from traffic_env import TrafficEnvironment
from q_learning_agent import QLearningAgent


env = TrafficEnvironment()

agent = QLearningAgent()

episodes = 100

reward_history = []

for episode in range(episodes):

    state = env.reset()

    total_reward = 0

    done = False

    while not done:

        action = agent.choose_action(state)

        next_state, reward, done = env.step(action)

        agent.learn(
            state,
            action,
            reward,
            next_state
        )

        state = next_state

        total_reward += reward

    reward_history.append(total_reward)

    print(
        f"Episode {episode + 1} "
        f"Reward: {total_reward}"
    )

plt.plot(reward_history)

plt.title("RL Traffic Light Training")

plt.xlabel("Episode")

plt.ylabel("Total Reward")

plt.savefig("graphs/training_rewards.png")

plt.show()