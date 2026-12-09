"""表格型 Q-Learning。

Q(s,a) <- Q(s,a) + alpha * [r + gamma * max_a' Q(s',a') - Q(s,a)]
"""

from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter

import numpy as np

from app.core.config import (
    RL_ALPHA_MAX,
    RL_ALPHA_MIN,
    RL_EPSILON_MAX,
    RL_EPSILON_MIN,
    RL_GAMMA_MAX,
    RL_GAMMA_MIN,
    RL_SEED,
)
from app.services.gridworld import GridWorld


@dataclass(frozen=True)
class QLearningResult:
    config: dict
    reward_history: list[float]
    success: bool
    path: list[tuple[int, int]]
    steps: int
    total_reward: float
    shortest_path_length: int
    training_seconds: float
    q_table_shape: tuple[int, int]
    successful_episodes: int
    training_success_rate: float


class QLearningTrainer:
    """每次请求创建一个 trainer，不共享训练状态。"""

    def __init__(self, env: GridWorld, seed: int = RL_SEED) -> None:
        self.env = env
        self.seed = seed

    def train(
        self,
        episodes: int,
        alpha: float,
        gamma: float,
        epsilon: float,
    ) -> QLearningResult:
        self._validate_params(episodes, alpha, gamma, epsilon)

        rng = np.random.default_rng(self.seed)
        q_table = np.zeros(
            (self.env.n_states, self.env.n_actions),
            dtype=np.float64,
        )

        reward_history: list[float] = []
        successful_episodes = 0
        started_at = perf_counter()

        for _ in range(episodes):
            state = self.env.reset()
            episode_reward = 0.0
            reached_goal = False

            for _ in range(self.env.max_steps):
                if rng.random() < epsilon:
                    action = int(rng.integers(0, self.env.n_actions))
                else:
                    action = int(np.argmax(q_table[state]))

                result = self.env.step(state, action)
                best_next = (
                    0.0
                    if result.done
                    else float(np.max(q_table[result.next_state]))
                )
                td_target = result.reward + gamma * best_next
                q_table[state, action] += alpha * (
                    td_target - q_table[state, action]
                )

                episode_reward += result.reward
                state = result.next_state

                if result.done:
                    reached_goal = True
                    break

            reward_history.append(float(episode_reward))
            if reached_goal:
                successful_episodes += 1

        training_seconds = perf_counter() - started_at
        path, path_reward, success = self._extract_greedy_path(q_table)

        return QLearningResult(
            config={
                "episodes": int(episodes),
                "alpha": float(alpha),
                "gamma": float(gamma),
                "epsilon": float(epsilon),
                "seed": int(self.seed),
                "max_steps_per_episode": int(self.env.max_steps),
            },
            reward_history=reward_history,
            success=success,
            path=path,
            steps=max(0, len(path) - 1),
            total_reward=float(path_reward),
            shortest_path_length=self.env.shortest_path_length,
            training_seconds=float(training_seconds),
            q_table_shape=(int(q_table.shape[0]), int(q_table.shape[1])),
            successful_episodes=int(successful_episodes),
            training_success_rate=float(successful_episodes / episodes),
        )

    def _extract_greedy_path(
        self,
        q_table: np.ndarray,
    ) -> tuple[list[tuple[int, int]], float, bool]:
        state = self.env.reset()
        path: list[tuple[int, int]] = [self.env.state_to_pos(state)]
        visited: set[int] = {state}
        total_reward = 0.0
        success = False

        for _ in range(self.env.max_steps):
            action = int(np.argmax(q_table[state]))
            result = self.env.step(state, action)
            total_reward += result.reward

            # 撞墙会留在原状态；继续走只会重复惩罚，直接结束提取。
            if result.next_state == state:
                break
            if result.next_state in visited:
                break

            state = result.next_state
            visited.add(state)
            path.append(self.env.state_to_pos(state))

            if result.done:
                success = True
                break

        return path, float(total_reward), success

    @staticmethod
    def _validate_params(
        episodes: int,
        alpha: float,
        gamma: float,
        epsilon: float,
    ) -> None:
        if episodes < 1:
            raise ValueError("episodes 必须大于 0")
        if not RL_ALPHA_MIN <= alpha <= RL_ALPHA_MAX:
            raise ValueError("alpha 超出允许范围")
        if not RL_GAMMA_MIN <= gamma <= RL_GAMMA_MAX:
            raise ValueError("gamma 超出允许范围")
        if not RL_EPSILON_MIN <= epsilon <= RL_EPSILON_MAX:
            raise ValueError("epsilon 超出允许范围")
