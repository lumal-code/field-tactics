import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.env_checker import check_env
from stable_baselines3.common.monitor import Monitor
from stable_baselines3.common.callbacks import CheckpointCallback

from .environment import RondoEnv

def main():
# Check that observations, actions, and return values fit SB3.
    check_env(RondoEnv())

    # Monitor records episode rewards and lengths.
    env = Monitor(RondoEnv())

    # model = PPO(
    #     "MlpPolicy",
    #     env,
    #     verbose=1,
    #     device="cpu",
    #     seed=42,
    # )

    model = PPO.load('rondo_defender', env=env, device="cpu")


    checkpoint_callback = CheckpointCallback(
        save_freq=100_000,
        save_path="checkpoints",
        name_prefix="rondo_defender",
    )

    model.learn(
        total_timesteps=1_000_000,
        callback=checkpoint_callback,
        reset_num_timesteps=False,
    )

    model.save("checkpoints/rondo_defender_final")

    env.close()

if __name__ == '__main__':
    main()
