
lose_weight = input("Would you like to lose weight? (yes/no): ").lower() == "yes"
gain_weight = input("Would you like to gain weight? (yes/no): ").lower() == "yes"
gain_flexibility = input("Would you like to gain flexibility? (yes/no): ").lower() == "yes"


if lose_weight and gain_weight and gain_flexibility:
    activity = "all"
elif lose_weight and gain_flexibility and not gain_weight:
    activity = "lose_weight-gain_flexibility"

elif gain_flexibility and gain_weight and not lose_weight:
    activity = "gain_weight-gain_flexibility"

elif lose_weight:
    activity = "lose_weight"

elif gain_flexibility:
    activity = "gain_flexibility"

elif gain_weight:
    activity = "gain_weight"

else:
    activity = "none"


# OUTPUTS 👇

if activity == "lose_weight":
    print("Try these exercises:")
    print("Running, Jump Rope, Burpees, Mountain Climbers, Cycling")

elif activity == "gain_weight":
    print("Try these exercises:")
    print("Squats, Deadlifts, Bench Press, Lunges, Pull-ups")

elif activity == "gain_flexibility":
    print("Try these exercises:")
    print("Hamstring Stretch, Cobra Stretch, Child’s Pose, Butterfly Stretch, Cat-Cow")

elif activity == "lose_weight-gain_flexibility":
    print("Mix of cardio + flexibility:")
    print("Jump Rope, Swimming, Dynamic Leg Swings, Yoga Flow, Mountain Climbers")

elif activity == "gain_weight-gain_flexibility":
    print("Strength + mobility combo:")
    print("Squats, Romanian Deadlifts, Hip Flexor Stretch, Pigeon Pose, Lunges")

else:
    print("No goal selected")