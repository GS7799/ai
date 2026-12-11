#2)

weather = ["Sunny", "Sunny", "Rainy", "Rainy", "Sunny", "Rainy"]
play = ["Yes", "Yes", "No", "No", "No", "Yes"]

yes = play.count("Yes") / len(play)
no = play.count("No") / len(play)

print("Prior Yes:", yes)
print("Prior No:", no)

sunny_yes = 2 / 3
sunny_no = 1 / 3

print("Likelihood Sunny given Yes:", sunny_yes)
print("Likelihood Sunny given No:", sunny_no)

if sunny_yes * yes > sunny_no * no:
    print("Prediction: Play Tennis")
else:
    print("Prediction: Not Play Tennis")
