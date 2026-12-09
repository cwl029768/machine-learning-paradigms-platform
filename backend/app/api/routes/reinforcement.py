"""强化学习路由。"""

from __future__ import annotations

from fastapi import APIRouter, Depends

from app.api.deps import get_gridworld
from app.core.config import (
    RL_ALPHA_MAX,
    RL_ALPHA_MIN,
    RL_EPSILON_MAX,
    RL_EPSILON_MIN,
    RL_EPISODES_MAX,
    RL_EPISODES_MIN,
    RL_GAMMA_MAX,
    RL_GAMMA_MIN,
)
from app.schemas.common import ApiResponse
from app.schemas.reinforcement import (
    RLTrainConfig,
    RLTrainRequest,
    RLTrainResult,
    RLEnvironmentResponse,
    RLParamLimits,
)
from app.services.gridworld import GridWorld
from app.services.q_learning import QLearningTrainer

router = APIRouter(prefix="/rl", tags=["Reinforcement Learning"])


@router.get(
    "/environment",
    response_model=ApiResponse[RLEnvironmentResponse],
    summary="获取 GridWorld 环境",
    description="返回网格尺寸、起点、终点、障碍物、动作、奖励和默认训练参数。",
)
def get_environment(
    env: GridWorld = Depends(get_gridworld),
) -> ApiResponse[RLEnvironmentResponse]:
    data = RLEnvironmentResponse(
        **env.to_dict(),
        default_params=RLTrainRequest(),
        param_limits=RLParamLimits(
            episodes=[RL_EPISODES_MIN, RL_EPISODES_MAX],
            alpha=[RL_ALPHA_MIN, RL_ALPHA_MAX],
            gamma=[RL_GAMMA_MIN, RL_GAMMA_MAX],
            epsilon=[RL_EPSILON_MIN, RL_EPSILON_MAX],
        ),
    )
    return ApiResponse[RLEnvironmentResponse](data=data)


@router.post(
    "/train",
    response_model=ApiResponse[RLTrainResult],
    summary="训练 Q-Learning 并生成路径",
    description=(
        "使用表格型 Q-Learning 训练 GridWorld。"
        "返回每轮累计奖励、最终贪心路径、训练成功率和 Q 表形状。"
        "每个 episode 有最大步数限制，避免无限循环。"
    ),
)
def train(
    payload: RLTrainRequest,
    env: GridWorld = Depends(get_gridworld),
) -> ApiResponse[RLTrainResult]:
    trainer = QLearningTrainer(env)
    result = trainer.train(
        episodes=payload.episodes,
        alpha=payload.alpha,
        gamma=payload.gamma,
        epsilon=payload.epsilon,
    )

    data = RLTrainResult(
        config=RLTrainConfig(**result.config),
        reward_history=result.reward_history,
        success=result.success,
        path=[list(position) for position in result.path],
        steps=result.steps,
        total_reward=result.total_reward,
        shortest_path_length=result.shortest_path_length,
        training_seconds=result.training_seconds,
        q_table_shape=list(result.q_table_shape),
        successful_episodes=result.successful_episodes,
        training_success_rate=result.training_success_rate,
    )
    return ApiResponse[RLTrainResult](data=data)
