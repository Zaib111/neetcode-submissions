class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        num_depending = defaultdict(int)
        dependents = defaultdict(list)
        q = deque()
        cur = 0
        for post, pre in prerequisites:
            num_depending[post] += 1
            dependents[pre].append(post)
        for crs in range(numCourses):
            if num_depending[crs] == 0:
                q.append(crs)
                cur += 1
        while q:
            crs = q.popleft()
            for dependent in dependents[crs]:
                num_depending[dependent] -= 1
                if num_depending[dependent] == 0:
                    q.append(dependent)
                    cur += 1
        
        return cur == numCourses