football = ["Chelsea","Arsenal","Liverpool","Spurs","Aston Villa","Manchester City","Manchester United","Newcastle","Leeds","Tottenham"]
score = [0,0,0,0,0,0,0,0,0,0]
for i in range(len(football)):
  points = int(input("Enter the points of football team " + football[i] + ":"))
  score[i]=points

for i in range(len(football)):
  print(football[i] + ": " + str(score[i]))

#find winner

length = len(score)
for i in range(1,length):
  itemToInsert = score[i]
  position = i + 1

  while position >= 0 and score[position] > itemToInsert:
    score[position + 1] = score[position]
    position = position -1
  score[position + 1 ] = itemToInsert

print("Winner is " + str(winner))