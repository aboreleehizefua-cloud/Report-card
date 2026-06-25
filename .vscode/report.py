# STUDENT REPORT CARD##
#    """asks how many subjects the student took, validating the input"""
num_subjects = int(input("How many subjects did you take? "))

total = 0
Highest = None
Lowest = None

for i in range(num_subjects):
    score = float(input(f"Enter score for subject{i +1}: "))
   
def get_valid_score(subject_label):

    """Asks the user for a score between 0 to 100 for the given subject.
    keep asking until a valid number in that range is entered."""
    while True:
        raw_input_value = input(f"Enter score for {subject_label} (0-100):")
        try:
            score = float(raw_input_value)
        except ValueError:
         print("That's not a number. Please  try again.")
         continue

        if score < 0 or score> 100:
         print("Score must be between 0 and 100. Please try again.")
         continue
        
        break
    
    total += score
    if Highest is None or score > Highest:
        Highest = score
    if Lowest is None or score < Lowest:
        Lowest = score
    
def calculate_average( total, count):
   """returns the average of 'total' over 'count' subjects."""
   return total / count


def get_grade(average):
   if average >= 70:
      return"A"
   elif average >= 60:
    return "B"
   elif average >= 50:
      return "C"
   elif average>= 40:
    return "D"
   else: 
      return "F"

print("\n ---REPORT CARD---")
print("Average score:{calculate_average[i]:.2f}")
print(f"Grade:  {get_grade}")
print(f"highest score: {Highest}")
print(f"lowest score  {Lowest}")
print("-------------")


while True:
   again = input("\nRun again for another student? (y/n): ").strip().lower()
   if again != "y":
      print("goodbye!")
      break
   




   