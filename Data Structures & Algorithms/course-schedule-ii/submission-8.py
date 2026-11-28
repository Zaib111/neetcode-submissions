class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        dependencies = defaultdict(int)
        dependents = defaultdict(list)
        for pre, post in prerequisites:
            dependencies[pre] += 1
            dependents[post].append(pre)
        for i in range(numCourses):
            if i not in dependencies:
                dependencies[i] = 0
        q = collections.deque()
        res = []
        for dependent in dependencies:
            if not dependencies[dependent]:
                q.append(dependent)
        
        while q:
            crs = q.popleft()
            res.append(crs)
            for dependent in dependents[crs]:
                dependencies[dependent] -= 1
                if not dependencies[dependent]:
                    q.append(dependent)
        
        if len(res) != numCourses: return []
        return res