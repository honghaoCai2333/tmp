from collections import deque
from typing import List, Optional, Any, Callable
from dataclasses import dataclass
@dataclass
class ThoughtNode:
    """思维树节点 - 请补充必要字段"""
    state: Any
    # TODO: 添加其他字段
    parent : Optional['ThoughtNode'] = None
    score : float = 0.0
    depth : int = 0
class TreeOfThoughts:
    """Tree of Thoughts 实现"""
    def init(
        self,
        thought_generator: Callable,
        state_evaluator: Callable,
        goal_checker: Callable,
        # TODO: 添加其他必要参数
    ):
        # TODO: 实现
        self.thought_generator = thought_generator
        self.state_evaluator = state_evaluator
        self.goal_checker = goal_checker

    def search(self, initial_state: Any, max_depth: int) -> Optional[ThoughtNode]:
        """执行搜索 - 至少实现一种搜索策略"""
        # TODO: 实现
        root = ThoughtNode(state = initial_state, score=1.0, depth=0)

        self._bfs(root, max_depth)

    def _bfs(self, root, max_depth):
        queue = deque([root])
        vis = set()

        while queue:
            current_node = queue.popleft()
            if self.goal_checker(current_node.state):
                return current_node

            if current_node.depth >= max_depth:
                continue
            next_state = self.thought_generator(current_node.state)

            for state_info in next_state:
                new_state_data = state_info

                score = self.state_evaluator(new_state_data)
                if score <= 0:
                    continue

                new_node = ThoughtNode(
                    state = new_state_data,
                    parent=current_node,
                    score=score,
                    depth=current_node.depth + 1,
                )
                queue.append(new_node)
        return None





class Point24Solver:
    """24点求解器"""
    def init(self):
        # TODO: 实现
        self.eng = TreeOfThoughts(
            thought_generator = self._thought_generator,
            state_evaluator = self._state_evaluator,
            goal_checker = self._goal_checker
        )

    def _thought_generator(self, current_state: List[tuple]) -> List[tuple]:
        next_thoughts = []
        n = len(current_state)
        if n < 2:
            return []

        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                val_a, expr_a = current_state[i]
                val_b, expr_b = current_state[j]
                remaining = [current_state[k] for k in range(n) if k != i and k != j]

                ops = [
                    (val_a + val_b),
                    (val_a - val_b),
                    (val_a * val_b),
                ]
                if abs(val_b) > 1e6:
                    ops.append((val_a / val_b))
                for res_val in ops:
                    new_state = remaining + [(res_val)]
                    next_thoughts.append(new_state)

        return next_thoughts


    def _state_evaluator(self, state : List[tuple]) -> float:
        if not state:
            return 0.0
        if len(state) == 1:
            if abs(state[0][0] - 24) < 1e-6:
                return 1.0
            else:
                return 0.0
        return 1.0

    def _goal_checker(self, state : List[tuple]) -> bool:
        if len(state) == 1:
            val = state[0][0]
            return abs(val - 24) < 1e6
        return False

    def solve(self, numbers: List[int]) -> Optional[str]:
        """
        求解24点
        Args:
            numbers: 4个数字
        Returns:
            表达式字符串，无解返回None
        """
        # TODO: 实现
        initial_state = [(float(x), str(x) for x in numbers)]
        res_node = self.eng.search(initial_state, 4)

        if res_node:
            final_val, final_expr = res_node.state[0]
            return f"{final_expr} = {final_val}"

        return None







