print("=== Smart School Day Planner ===")
print("Answer 3 quick questions and I will plan your day! \n")

day = input("What day is it? ( Monday to Sunday ):").strip().capitalize()
weather = input("What is the weather? ( Sunny / Rainy / Cloudy) :").strip().lower()
homework = input(" Is your homework done? (Yes/No): ").strip().lower()

print()
print(f"=== Your plan for {day} ===")
print("-" * 35)


if day in ("Saturday", "Sunday"): 
    print("Day type    : Weekend - Enjoy your free time!")
elif day == "Monday": 
    print("Day type    : First day of the week. Pack your weekly planner.")
elif day == "Friday": 
    print("Day type    : Last day of school for the week. Study a little longer.") 
elif day in ("Tuesday", "Wednesday", "Thursday"): 
    print("Day type    : Regular day of school. Stay focused and study hard!")
else:
     print("Day type   : Day not recognised. Please check the spelling!...")

if weather == "sunny" and homework == "yes": 
     print("After school: Head to the park - Great weather and homework is done!")

if weather == "rainy" or weather == "cloudy":
    print("Weather tip : Pack your umbrella - It may get wet outside")

if not (homework == "yes"): 
    print("Homework   : Not complete yet. Finish it before going out!")

if weather == "rainy" and not (homework == "yes"): 
    print("Best plan   : Stay in, finish your homework, the watch your favourite show.")
elif weather == "sunny" and homework == "yes" and not(day in ("Saturday", "Sunday")): 
    print("Best plan   : All set for a great school day. You are well prepared!")
elif day in ("Saturday", "Sunday") and weather == "sunny": 
    print("Best plan   : Perfect weekend weather - Head out to play")            
else:
    print("Best plan   : Take it one step at a time -  You got this!")

print()         
print("Plan complete! Have a wonderful day!")                    