#code to add subject scores in 3 subjects and calculate total and average   
#taking input from user
subject1 = float(input("Enter score for subject 1: "))
subject2 = float(input("Enter score for subject 2: "))
subject3 = float(input("Enter score for subject 3: "))
#calculating total and average
total_score = subject1 + subject2 + subject3
average_score = total_score / 3
#displaying the results
print("Total Score: ", total_score)
print("Average Score: ", average_score)
