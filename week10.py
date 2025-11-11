#25
keys = input().split()
values = list(map(int, input().split()))

data = dict(zip(keys, values))

selected_keys = ['bravo', 'charlie', 'echo', 'foxtrot', 'golf']
result = {k: data[k] for k in selected_keys}

print(result)

#26
park = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}
print('english:', park['english'])
print('science:', park['science'])

#27
kim = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

for subject in kim:
    kim[subject] = 100

print(kim)

#28
lee = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

if 'english' in lee:
    del lee['english']

print(lee)

#29
lim = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

for key, value in lim.items():
    print(key, value)

#30
choi = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

high_scores = {k: v for k, v in choi.items() if v >= 90}

for key in high_scores.keys():
    print(key)

#31
yoo = {'korean': 94, 'english': 91, 'mathematics': 89, 'science': 83}

average = sum(yoo.values()) / len(yoo)

print('평균:', average)