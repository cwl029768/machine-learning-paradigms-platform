"""强化学习接口的请求与响应结构。"""

from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, Field

from app.core.config import (
    RL_ALPHA_MAX,
    RL_ALPHA_MIN,
    RL_DEFAULT_ALPHA,
    RL_DEFAULT_EPSILON,
    RL_DEFAULT_EPISODES,
    RL_DEFAULT_GAMMA,
    RL_EPSILON_MAX,
    RL_EPSILON_MIN,
    RL_EPISODES_MAX,
    RL_EPISODES_MIN,
    RL_GAMMA_MAX,
    RL_GAMMA_MIN,
    RL_MAX_STEPS,
    RL_SEED,
)

Coordinate = Annotated[list[int], Field(min_length=2, max_length=2)]


class RLTrainRequest(BaseModel):
    episodes: int = Field(
        default=RL_DEFAULT_EPISODES,
        ge=RL_EPISODES_MIN,
        le=RL_EPISODES_MAX,
        description="训练轮数",
    )
    alpha: float = Field(
        default=RL_DEFAULT_ALPHA,
        ge=RL_ALPHA_MIN,
        le=RL_ALPHA_MAX,
        description="学习率",
    )
    gamma: float = Field(
        default=RL_DEFAULT_GAMMA,
        ge=RL_GAMMA_MIN,
        le=RL_GAMMA_MAX,
        description="折扣因子",
    )
    epsilon: float = Field(
        default=RL_DEFAULT_EPSILON,
        ge=RL_EPSILON_MIN,
        le=RL_EPSILON_MAX,
        description="epsilon-greedy 探索率",
    )


class RLTrainConfig(RLTrainRequest):
    seed: int = Field(default=RL_SEED, description="随机种子")
    max_steps_per_episode: int = Field(
        default=RL_MAX_STEPS,
        description="每个 episode 的最大步数",
    )


class ActionInfo(BaseModel):
    id: int = Field(description="动作编号")
    name: str = Field(description="动作名称")
    delta: list[int] = Field(description="行列增量 [d_row, d_col]")


class RewardConfig(BaseModel):
    step: float = Field(description="普通移动奖励")
    wall: float = Field(description="撞墙/障碍物奖励")
    goal: float = Field(description="到达终点奖励")


class RLParamLimits(BaseModel):
    episodes: list[int] = Field(description="训练轮数范围")
    alpha: list[float] = Field(description="学习率范围")
    gamma: list[float] = Field(description="折扣因子范围")
    epsilon: list[float] = Field(description="探索率范围")


class RLEnvironmentResponse(BaseModel):
    width: int = Field(description="网格宽度")
    height: int = Field(description="网格高度")
    start: Coordinate = Field(description="起点 [row, col]")
    goal: Coordinate = Field(description="终点 [row, col]")
    obstacles: list[Coordinate] = Field(description="障碍物坐标列表")
    actions: list[ActionInfo] = Field(description="四个动作")
    rewards: RewardConfig = Field(description="奖励配置")
    max_steps_per_episode: int = Field(description="每个 episode 最大步数")
    shortest_path_length: int = Field(description="BFS 理论最短步数")
    reachable: bool = Field(description="起点到终点是否可达")
    default_params: RLTrainRequest = Field(description="默认训练参数")
    param_limits: RLParamLimits = Field(description="参数允许范围")


class RLTrainResult(BaseModel):
    config: RLTrainConfig = Field(description="本次训练实际使用的参数")
    reward_history: list[float] = Field(description="每个 episode 的累计奖励")
    success: bool = Field(description="贪心路径是否到达终点")
    path: list[Coordinate] = Field(description="最终路径坐标，包含起点；成功时包含终点")
    steps: int = Field(ge=0, description="路径移动步数")
    total_reward: float = Field(description="按最终路径重放得到的总奖励")
    shortest_path_length: int = Field(description="BFS 理论最短步数")
    training_seconds: float = Field(ge=0.0, description="本次训练耗时（秒）")
    q_table_shape: list[int] = Field(description="Q 表形状 [状态数, 动作数]")
    successful_episodes: int = Field(ge=0, description="训练期间成功到达终点的 episode 数")
    training_success_rate: float = Field(
        ge=0.0,
        le=1.0,
        description="训练成功率 = successful_episodes / episodes",
    )
