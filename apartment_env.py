import gymnasium as gym
from gymnasium import spaces
import numpy as np
import random


class ApartmentEnv(gym.Env):

    def __init__(self):

        self.agent_count = 5
        self.max_hp = 10

        # action
        self.action_space = spaces.Discrete(3)

        # state
        self.observation_space = spaces.Box(
            low=0,
            high=20,
            shape=(4,),
            dtype=np.float32
        )

        self.reset()

    def reset(self, seed=None, options=None):
        print("\n===== new episode =====")
        self.hp = [10] * self.agent_count
        self.food = [5] * self.agent_count

        self.agent_id = 0

        return self._get_state(), {}

    def _get_state(self):

        me = self.agent_id

        alive = sum(1 for h in self.hp if h > 0)

        return np.array([
            self.hp[me],
            self.food[me],
            alive,
            random.random()
        ], dtype=np.float32)

    def step(self, action):

        reward = 0

        me = self.agent_id

        if self.hp[me] <= 0:
            return self._get_state(), -5, True, False, {}

        # 搜索
        if action == 0:

            if random.random() < 0.2:
                self.food[me] += 2
                print("agent",me,"found food")
                reward += 1

        # 攻击
        elif action == 1:

            targets = [i for i in range(self.agent_count) if i != me and self.hp[i] > 0]

            if targets:

                t = random.choice(targets)

                self.hp[t] -= 2
                print("agent",me,"attack",t)
                if self.hp[t] <= 0:
                    self.food[me] += self.food[t]
                    print("agent",me,"killed",t)
                    reward += 5

        # 休息
        elif action == 2:
            pass

        # ===== 其他人随机行动 =====

        for i in range(self.agent_count):

            if i == me:
                continue

            if self.hp[i] <= 0:
                continue

            act = random.randint(0, 2)

            # 搜索
            if act == 0:

                if random.random() < 0.2:
                    self.food[i] += 2
                    print("agent", i, "found food")

            # 攻击
            elif act == 1:

                targets = [j for j in range(self.agent_count) if j != i and self.hp[j] > 0]

                if targets:

                    t = random.choice(targets)

                    self.hp[t] -= 2
                    print("agent", i, "attack", t)

                    if self.hp[t] <= 0:
                        self.food[i] += self.food[t]
                        print("agent", i, "killed", t)

        # ===== 生存消耗 =====

        for i in range(self.agent_count):

            if self.hp[i] <= 0:
                continue

            self.food[i] -= 2

            if self.food[i] < 0:
                self.hp[i] -= 1

        done = False

        if self.hp[me] <= 0:
            reward -= 5
            done = True

        reward += 0.1

        return self._get_state(), reward, done, False, {}
