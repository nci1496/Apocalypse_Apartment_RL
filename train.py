from stable_baselines3 import DQN
from apartment_env import ApartmentEnv

env = ApartmentEnv()

model = DQN(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=0.001,
    buffer_size=10000,
)

model.learn(total_timesteps=50000)

model.save("apartment_ai")