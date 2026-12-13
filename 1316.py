
n = int(input())
count = 0

for _ in range(n):
    word = input()
    seen = []

    for i in range(len(word)):
        if word[i] != word[i-1] if i > 0 else True:
            if word[i] in seen:
                break
            seen.append(word[i])
    else:
        count += 1

print(count)
