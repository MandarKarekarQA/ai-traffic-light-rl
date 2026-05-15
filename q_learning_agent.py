import random


class QLearningAgent:
    def __init__(self, learning_rate=0.1, discount_factor=0.9, epsilon=0.2):
        self.q_table = {}
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.epsilon = epsilon
        self.actions = [0, 1]  # 0 = NS green, 1 = EW green

    def get_q_value(self, state, action):
        return self.q_table.get((state, action), 0.0)

    def choose_action(self, state):
        if random.random() < self.epsilon:
            return random.choice(self.actions)

        q_values = [self.get_q_value(state, action) for action in self.actions]
        max_q = max(q_values)

        best_actions = [
            action for action in self.actions
            if self.get_q_value(state, action) == max_q
        ]

        return random.choice(best_actions)

    def learn(self, state, action, reward, next_state):
        current_q = self.get_q_value(state, action)

        next_q_values = [
            self.get_q_value(next_state, next_action)
            for next_action in self.actions
        ]

        max_next_q = max(next_q_values)

        new_q = current_q + self.learning_rate * (
            reward + self.discount_factor * max_next_q - current_q
        )

        self.q_table[(state, action)] = new_q