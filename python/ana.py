from collections import defaultdict

def gp_anagram(words):
    groups = defaultdict(list)

    for word in words:
        key = ''.join(sorted(word))
        groups[key].append(word)

    return groups.values()



ans = gp_anagram(["eat", "tea", "tan", "ate", "nat", "bat"])
print(ans)