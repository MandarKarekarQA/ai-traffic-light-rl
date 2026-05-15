import random


class TrafficEnvironment:
    def __init__(self):
        self.ns_queue = 0
        self.ew_queue = 0
        self.current_light = 0  # 0 = North/South green, 1 = East/West green
        self.step_count = 0

    def reset(self):
        self.ns_queue = random.randint(5, 10)
        self.ew_queue = random.randint(5, 20)
        self.current_light = 0
        self.step_count = 0
        return self.get_state()

    def get_state(self):
        return (self.ns_queue, self.ew_queue, self.current_light)

    def step(self, action):
        self.current_light = action

        self.ns_queue += random.randint(1, 6)
        self.ew_queue += random.randint(2, 8)

        if self.current_light == 0:
            self.ns_queue = max(0, self.ns_queue - 6)
        else:
            self.ew_queue = max(0, self.ew_queue - 6)

        total_waiting = self.ns_queue + self.ew_queue
        reward = -total_waiting

        self.step_count += 1
        done = self.step_count >= 50

        return self.get_state(), reward, done

    def render(self):
        print(f"NS Queue: {self.ns_queue} | EW Queue: {self.ew_queue} | Light: {self.current_light}")