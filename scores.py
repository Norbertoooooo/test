scores = {"John":78,"sarah":90,"james":65,"mary":85}

total=0
count=0
above_80=0

for name, score in scores.items():
    total += score
    count += 1
    if score >=80:
        above_80 += 1

average = total / count

print("Total score:", total)
print("Average score:",average)
print("Nuber of students with 80 or above:", above_80)