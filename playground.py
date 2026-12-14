# prog_len = 2
# for i in range (0,7):
#     value = prog_len + (prog_len+1)*i
#     print(f"{value},", end=" ")
# # current_programming.len + (current_programming+1)*i


occurences = {"r": 4, "o": 3, "y": 1, "g": 4}

newlist = sorted(occurences.items(),
                 key=lambda item: item[1], reverse=True)
print(newlist)

print(newlist[0][0])
