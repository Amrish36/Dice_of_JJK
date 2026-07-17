import random

while True:

 print("---The DICE---")
 cookie = input("do you want to roll a dice? [type: yes or no] ").strip().lower()

 if cookie == "yes":
  dice_roller = random.randint(1,6)

  print(f"you've got: {dice_roller}")

  if dice_roller == 1:
    print("lucky one[Hakari huh?]")
    print("https://www.youtube.com/shorts/9A5hyA0uVac")
  elif dice_roller == 2:
   print("pretty mid like Naoya")
   print("https://www.youtube.com/shorts/3JL_s2UHpSI")
  elif dice_roller == 3:
   print("pretty mid like Naoya")
   print("https://www.youtube.com/shorts/3JL_s2UHpSI")
  elif dice_roller == 4:
   print("pretty mid like Naoya")
   print("https://www.youtube.com/shorts/3JL_s2UHpSI")
  elif dice_roller == 5:
   print("pretty good like Megumi")
   print("https://www.youtube.com/shorts/lrAs6q8lGcg")
  elif dice_roller == 6:
    print("YOU ARE THE HONORED ONE!")
    print("https://www.youtube.com/shorts/wpGUCZRDQPQ")

 elif cookie == "no":

  print("GG's bummer")
  break

 else:

  print("do you know to type small kid?")
  print("here go learn: https://www.typing.com/student/lessons")
  print("the dice will protest until you learn KID!!")
  break
