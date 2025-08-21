from typing import List
from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # indegree untuk simpan jumlah prasyarat tiap course
        indegree = [0] * numCourses
        # adjacency list untuk graph
        graph = [[] for _ in range(numCourses)]

        # bangun graph
        for course, pre in prerequisites:
            graph[pre].append(course)
            indegree[course] += 1

        # queue untuk course tanpa prasyarat
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        order = []

        while queue:
            cur = queue.popleft()
            order.append(cur)

            # kurangi indegree tetangga
            for neighbor in graph[cur]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # kalau semua course bisa diambil
        return order if len(order) == numCourses else []
