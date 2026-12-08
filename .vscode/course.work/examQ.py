# [a,b,c]
answers = [
    [False,False,True],
    [True,False,False],
    [False,False,True],
    [False,True,False],
    [False,True,False]
    [False,False,True],
    [True,False,False],
    [False,False,True],
    [False,True,False],
    [False,True,False]
]

counta = 0
countb = 0
countc = 0
for i in len(answers):
    if answers[i][0] == True:
        counta = counta + 1
    elif answers[i][1] == True:
        countb = countb + 1
    elif answers[i][2] == True:
        countc = countc + 1

########################

if counta > countb and counta > countc:
    print("counta is the biggest")
elif countb > counta and countb > countc:
    print("countb is the biggest")
elif countc > countb and countc > counta:
    print("countc is the biggest")