import sys

# Command-line input
if len(sys.argv) == 7:
    script_name = sys.argv[0]
    emp_id = sys.argv[1]
    team = sys.argv[2]
    month = sys.argv[3]
    task1 = int(sys.argv[4])
    task2 = int(sys.argv[5])
    task3 = int(sys.argv[6])
else:
    script_name = sys.argv[0]
    emp_id = "EMP101"
    team = "Development"
    month = "January"
    task1 = 12
    task2 = 10
    task3 = 14

# Productivity calculation
total_tasks = task1 + task2 + task3
average_tasks = total_tasks / 3

# Display report
print("Script:", script_name)
print("Employee ID:", emp_id)
print("Team:", team)
print("Month:", month)
print("Tasks Completed:", task1, task2, task3)
print("Total Tasks:", total_tasks)
print("Average Tasks per Category:", average_tasks)

# Productivity level decision
if average_tasks >= 15:
    level = "Outstanding Productivity"
elif average_tasks >= 10:
    level = "High Productivity"
elif average_tasks >= 7:
    level = "Moderate Productivity"
else:
    level = "Low Productivity"

print("Productivity Level:", level)
