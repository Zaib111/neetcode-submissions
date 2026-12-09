class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        q = deque()
        courses_done = 0
        dependents = defaultdict(list)
        num_depending = defaultdict(int)
        for post, pre in prerequisites:
            dependents[pre].append(post)
            num_depending[post] += 1
        for crs in range(numCourses):
            if num_depending[crs] == 0:
                q.append(crs)
                courses_done += 1
                res.append(crs)

        while q:
            crs = q.popleft()
            for dependent in dependents[crs]:
                num_depending[dependent] -= 1
                if num_depending[dependent] == 0:
                    q.append(dependent)
                    courses_done += 1
                    res.append(dependent)
        return res if courses_done == numCourses else []