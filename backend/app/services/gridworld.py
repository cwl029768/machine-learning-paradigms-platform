"""GridWorld 环境。

状态：row * width + col
动作：0=上，1=右，2=下，3=左
转移：撞墙/障碍物时留在原地并得到惩罚；到达终点后 episode 结束。
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass

from app.core.config import RL_MAX_STEPS

DEFAULT_START: tuple[int, int] = (0, 0)
DEFAULT_GOAL: tuple[int, int] = (9, 9)

# 10x10 固定地图，保证起点和终点之间可达。
DEFAULT_LAYOUT: tuple[str, ...] = (
    "S.........",
    "..........",
    "########..",
    "..........",
    "..........",
    "..########",
    "..........",
    "..........",
    "..........",
    ".........G",
)

STEP_REWARD = -1.0
WALL_REWARD = -5.0
GOAL_REWARD = 100.0


@dataclass(frozen=True)
class Action:
    id: int
    name: str
    delta: tuple[int, int]


ACTIONS: tuple[Action, ...] = (
    Action(id=0, name="up", delta=(-1, 0)),
    Action(id=1, name="right", delta=(0, 1)),
    Action(id=2, name="down", delta=(1, 0)),
    Action(id=3, name="left", delta=(0, -1)),
)


@dataclass(frozen=True)
class StepResult:
    next_state: int
    reward: float
    done: bool
    hit_wall: bool


class GridWorld:
    """确定性的离散网格环境。"""

    def __init__(
        self,
        layout: tuple[str, ...] = DEFAULT_LAYOUT,
        start: tuple[int, int] = DEFAULT_START,
        goal: tuple[int, int] = DEFAULT_GOAL,
        max_steps: int = RL_MAX_STEPS,
    ) -> None:
        if not layout:
            raise ValueError("地图不能为空")
        if max_steps <= 0:
            raise ValueError("max_steps 必须大于 0")

        self._validate_layout(layout, start, goal)

        self.layout = layout
        self.height = len(layout)
        self.width = len(layout[0])
        self.start = start
        self.goal = goal
        self.max_steps = max_steps
        self.n_states = self.width * self.height
        self.n_actions = len(ACTIONS)

        self.obstacles = frozenset(
            (row, col)
            for row, line in enumerate(layout)
            for col, cell in enumerate(line)
            if cell == "#"
        )

        shortest_path = self._bfs_shortest_path()
        if shortest_path is None:
            raise ValueError("GridWorld 地图中起点到终点不可达")
        self._shortest_path = shortest_path

    @staticmethod
    def _validate_layout(
        layout: tuple[str, ...],
        start: tuple[int, int],
        goal: tuple[int, int],
    ) -> None:
        width = len(layout[0])
        if width == 0:
            raise ValueError("地图宽度不能为 0")
        if any(len(row) != width for row in layout):
            raise ValueError("地图每一行的长度必须一致")
        if any(cell not in ".#SG" for row in layout for cell in row):
            raise ValueError("地图只允许包含 '.', '#', 'S', 'G'")

        height = len(layout)
        for name, position in (("start", start), ("goal", goal)):
            row, col = position
            if not (0 <= row < height and 0 <= col < width):
                raise ValueError(f"{name} 超出地图范围: {position}")
        if start == goal:
            raise ValueError("起点和终点不能相同")
        if layout[start[0]][start[1]] != "S":
            raise ValueError("start 必须对应地图中的 'S'")
        if layout[goal[0]][goal[1]] != "G":
            raise ValueError("goal 必须对应地图中的 'G'")

    @property
    def reachable(self) -> bool:
        return True

    @property
    def shortest_path_length(self) -> int:
        return len(self._shortest_path) - 1

    @property
    def shortest_path(self) -> list[tuple[int, int]]:
        return list(self._shortest_path)

    def reset(self) -> int:
        return self.pos_to_state(self.start)

    def pos_to_state(self, position: tuple[int, int]) -> int:
        row, col = position
        return row * self.width + col

    def state_to_pos(self, state: int) -> tuple[int, int]:
        if not 0 <= state < self.n_states:
            raise ValueError(f"非法状态: {state}")
        return divmod(state, self.width)

    def step(self, state: int, action: int) -> StepResult:
        if not 0 <= action < self.n_actions:
            raise ValueError(f"非法动作: {action}")

        row, col = self.state_to_pos(state)
        delta_row, delta_col = ACTIONS[action].delta
        next_row = row + delta_row
        next_col = col + delta_col

        in_bounds = 0 <= next_row < self.height and 0 <= next_col < self.width
        next_position = (next_row, next_col)

        if not in_bounds or next_position in self.obstacles:
            return StepResult(
                next_state=state,
                reward=WALL_REWARD,
                done=False,
                hit_wall=True,
            )

        next_state = self.pos_to_state(next_position)
        if next_position == self.goal:
            return StepResult(
                next_state=next_state,
                reward=GOAL_REWARD,
                done=True,
                hit_wall=False,
            )

        return StepResult(
            next_state=next_state,
            reward=STEP_REWARD,
            done=False,
            hit_wall=False,
        )

    def is_valid_path(self, path: list[tuple[int, int]]) -> bool:
        if not path or tuple(path[0]) != self.start:
            return False

        for position in path:
            row, col = position
            if not (0 <= row < self.height and 0 <= col < self.width):
                return False
            if (row, col) in self.obstacles:
                return False

        for previous, current in zip(path, path[1:]):
            if abs(previous[0] - current[0]) + abs(previous[1] - current[1]) != 1:
                return False

        return True

    def path_reaches_goal(self, path: list[tuple[int, int]]) -> bool:
        return self.is_valid_path(path) and tuple(path[-1]) == self.goal

    def _bfs_shortest_path(self) -> list[tuple[int, int]] | None:
        queue: deque[tuple[int, int]] = deque([self.start])
        visited: set[tuple[int, int]] = {self.start}
        parent: dict[tuple[int, int], tuple[int, int] | None] = {self.start: None}

        while queue:
            current = queue.popleft()
            if current == self.goal:
                path: list[tuple[int, int]] = []
                node: tuple[int, int] | None = current
                while node is not None:
                    path.append(node)
                    node = parent[node]
                path.reverse()
                return path

            row, col = current
            for action in ACTIONS:
                next_row = row + action.delta[0]
                next_col = col + action.delta[1]
                next_position = (next_row, next_col)
                if not (0 <= next_row < self.height and 0 <= next_col < self.width):
                    continue
                if next_position in self.obstacles:
                    continue
                if next_position in visited:
                    continue
                visited.add(next_position)
                parent[next_position] = current
                queue.append(next_position)

        return None

    def to_dict(self) -> dict:
        return {
            "width": self.width,
            "height": self.height,
            "start": list(self.start),
            "goal": list(self.goal),
            "obstacles": [[row, col] for row, col in sorted(self.obstacles)],
            "actions": [
                {"id": action.id, "name": action.name, "delta": list(action.delta)}
                for action in ACTIONS
            ],
            "rewards": {
                "step": STEP_REWARD,
                "wall": WALL_REWARD,
                "goal": GOAL_REWARD,
            },
            "max_steps_per_episode": self.max_steps,
            "shortest_path_length": self.shortest_path_length,
            "reachable": self.reachable,
        }
