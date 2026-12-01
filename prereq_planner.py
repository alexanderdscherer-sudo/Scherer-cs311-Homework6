"""
Homework 6: The Prerequisite Planner -- starter.

Complete has_cycle and topological_sort below. See
Homework 6 The Prerequisite Planner.md, Part B, for the full requirements.
"""

from typing import Dict, List, Optional


def has_cycle(graph: Dict[str, List[str]]) -> bool:
    """
    Recursive DFS. Track both a permanent "visited" set and a
    temporary "on the current recursion path" set to detect back
    edges (Part A, Question 4). Must work across disconnected
    components.
    """
    all_nodes: Set[str]=set(graph.keys())
    visited: Set[str] = set()
    recursion_path: Set[str] = set()

    def dfs(node: str) -> bool:
        if node in recursion_path:
            return True
        if node in visited:
            return False

        visited.add(node)
        recursion_path.add(node)

        for neighbor in graph.get(node, []):
            if dfs(neighbor):
                return True

        recursion_path.remove(node)
        return False

    for node in all_nodes:
        if node not in visited:
            if dfs(node):
                return True
    return False


def topological_sort(graph: Dict[str, List[str]]) -> Optional[List[str]]:
    """
    Return a valid topological order via DFS finish-time ordering
    (Part A, Questions 2-3), or None if the graph contains a cycle.
    """
    if has_cycle(graph):
        return None

    visited: Set[str] = set()
    order: List[str] = []

    def dfs(node: str):
        if node in visited:
            return
        visited.add(node)
        for neighbor in graph.get(node, []):
            dfs(neighbor)
        order.append(node)

    for node in graph.keys():
        if node not in visited:
            dfs(node)

    order.reverse()
    return order
