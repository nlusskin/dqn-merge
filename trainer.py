import multiprocessing as mp
import os

from stable_baselines3 import DQN
from stable_baselines3.common.monitor import Monitor
from stable_baselines3.common.callbacks import EvalCallback, CheckpointCallback

import gymnasium as gym
import highway_env

from helpers import LinearSchedule

schedule_mapper = {
    'linear': LinearSchedule 
}

def train_dqn_for_level(
    coop_level: str,
    run_name: str,
    cfg: dict,
    **k
):
    """
    Train a DQN policy on merge-v0 at a given coop level using make_merge_env().
    Saves under {save_dir}/dqn_<level>_seed<seed>/
    Returns (model, run_dir).
    """
    print(f"Training with coop level: {coop_level}, {cfg['other_vehicles_type']}")
    print("Config ::", k)
    run_dir = os.path.join("runs", run_name)
    best_run_dir = os.path.join(run_dir, "best")
    os.makedirs(best_run_dir, exist_ok=True)
    
    train_env = gym.make('merge-v0', render_mode='rgb_array', config=cfg)
    eval_env = gym.make('merge-v0', render_mode='rgb_array', config=cfg)
    eval_env.action_space.seed(42)

    eval_cb = EvalCallback(
        eval_env,
        best_model_save_path=os.path.join(run_dir, "best"),
        log_path=run_dir,
        eval_freq=1_000,
        n_eval_episodes=20,      # more stable eval signal
        deterministic=True,
        render=False,
    )
    ckpt_cb = CheckpointCallback(
        save_freq=5_000,
        save_path=run_dir,
        name_prefix="ckpt"
    )

    if isinstance(k['learning_rate'], tuple):
        j,v = k['learning_rate']
        k['learning_rate'] = schedule_mapper[j](v)

    model = DQN(
        k['policy'],
        train_env,
        learning_rate=k['learning_rate'],
        buffer_size=k['buffer_size'],
        learning_starts=k['learning_starts'],
        batch_size=k['batch_size'],
        gradient_steps=k['gradient_steps'],
        gamma=k['gamma'],
        tau=k['tau'],
        train_freq=k['train_freq'],
        target_update_interval=k['target_update_interval'],
        exploration_fraction=k['exploration_fraction'],
        exploration_final_eps=k['exploration_final_eps'],
        verbose=k.get('verbosity', 0),
        device=k['device'],
        seed=42, # not really sure whether this should be seeded
        tensorboard_log=run_dir,
    )

    model.learn(total_timesteps=k['samples'], callback=[eval_cb, ckpt_cb], progress_bar=True)
    model.save(os.path.join(run_dir, "final_model"))
    print(f"[done] {coop_level}: models saved under {run_dir}")
    return model, run_dir


def generate_config(coop_level: int, duration: int = 100, traffic_count: int = 15) -> dict:
    """
    Generates the environment config.
    
    Args:
        coop_level: Level of cooperation (1-5)
        duration: Episode length in steps (Default 100 to prevent timeouts)
        traffic_count: Number of cars to SPAWN (Default 15). 
                       Lower this to 5 or 10 to test easier scenarios.
    """
    return {
        # 1. Global Environment Settings
        "duration": duration,       # Fixes the "Timeout" bug
        "vehicles_count": traffic_count, # Controls actual traffic density
        "vehicles_density": 1,      # Linear density
        
        # 2. Reward Shaping (Optional: Encourage Merging)
        # "collision_reward": -5,    # Penalty for crashing
        # "right_lane_reward": 0.5,  # Reward for being in the rightmost MAIN lane
        # "high_speed_reward": 0.4,  # Reward for driving fast (encourages merging)
        # "reward_speed_range": [20, 30],

        # 3. Observation Settings (MUST MATCH TRAINED MODEL)
        "observation": {
            "type": "Kinematics",
            "vehicles_count": 15,  
            "normalize": True,
            "relative": True,
        },
        
        # 4. Background Traffic Behavior
        "other_vehicles_type": f"custom_vehicles.CustomCoop{coop_level}IDMVehicle"
    }


def train_for_levels(
    levels: range,
    run_name: str,
    **kwargs
) -> None:
    """
    Trains a DQN per coop level and saves into runs/dqn_<level>_s<seed>/...
    Returns a summary dict with paths.
    """
    with mp.Pool(len(levels)) as p:
        threads = []
        for level in levels:
            unique_run_name = f"{run_name}_level{level}"
            print("Training for level:", level)
            kwargs = { **kwargs } 
            # kwargs["device"] = f"cuda:{level}"
            kwargs["device"] = f"cuda:0"
            cfg = generate_config(coop_level=level)
            # Fixing potential data race issue 
            unique_subfolder = os.path.join(run_name, f"level_{level}")
            
            res = p.apply_async(
                train_dqn_for_level, 
                (level, unique_subfolder, cfg), # Pass the nested path here
                kwargs,
            )
            threads.append(res)
        [res.get() for res in threads]