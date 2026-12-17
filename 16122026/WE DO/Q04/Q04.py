record_score = [70, -1, 90, 70, 90, 101, 85]
valid_score = []

largest = record_score[0]
runner_up = record_score[1]

for i in record_score:
    if(i<101 and i>-1):
        valid_score.append(i)
print(valid_score)

for i in valid_score:
    if(i>largest):
        runner_up = largest
        largest = i
    elif i > runner_up and i != largest:
        runner_up = i

if(len(valid_score) > 2):
    print("Largest : ",largest)
    print("Runner Up : ",runner_up)
else:
    print("valid score : ",valid_score)
        
    

