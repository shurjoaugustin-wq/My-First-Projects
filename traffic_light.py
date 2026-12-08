# Smart Traffic Light System
# Created by a future Computer Science student!
# Created by Shurjo

print("--- Welcome to Traffic Light Simulator ---")
light = input("Enter traffic light color (Red, Yellow, Green): ").lower() 
# .lower() converts user input to lowercase so 'RED', 'Red', and 'red' all work the same

if light == "red":
    print("STOP! Do not cross the road.")
elif light == "yellow":
    print("WAIT! Get ready to stop or go.")
elif light == "green":
    print("GO! The road is clear.")
else:
    print("Invalid color! Please enter Red, Yellow, or Green.")
