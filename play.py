from stable_baselines3 import DQN
from apartment_env import ApartmentEnv

env = ApartmentEnv()

model = DQN.load("apartment_ai")

obs,_ = env.reset()

for i in range(50):

    action,_ = model.predict(obs)

    obs,reward,done,_,_ = env.step(action)

    print("action:",action,"reward:",reward)

    if done:
        break