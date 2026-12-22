class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        dependents = defaultdict(list)
        dependencies = {c: 0 for word in words for c in word}
        q = deque()
        res = ""

        for i in range(len(words)):
            if i != len(words) - 1:
                for j in range(min(len(words[i]), len(words[i + 1]))):
                    first, second = words[i][j], words[i + 1][j]
                    if first != second:
                        dependencies[second] += 1
                        dependents[first].append(second)
                        break
                else:
                    if len(words[i]) > len(words[i + 1]):
                        return ""
        
        for i in dependencies:
            if dependencies[i] == 0:
                q.append(i)
        
        while q:
            i = q.popleft()
            res += i
            for dependent in dependents[i]:
                dependencies[dependent] -= 1
                if dependencies[dependent] == 0:
                    q.append(dependent)
        
        return res if len(res) == len(dependencies) else ""
                