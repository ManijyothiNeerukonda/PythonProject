student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
print(range(1, 10))
print(max(student_scores))
print(sum(student_scores))

for score in student_scores:
    #print(score)
    for num in range(0,len(student_scores)):
      if score > student_scores[0]:
           max_score = score

print(f"highest score {max_score}")

max_score=0
for score in student_scores:
    #print(score)
    if score > max_score:
           max_score = score

print(f"highest score {max_score}")