
n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    processes.append([f"P{i+1}", bt])

# Sort processes based on Burst Time
processes.sort(key=lambda x: x[1])

wt = [0] * n
tat = [0] * n

# Calculate Waiting Time
for i in range(1, n):
    wt[i] = wt[i-1] + processes[i-1][1]

# Calculate Turnaround Time
for i in range(n):
    tat[i] = wt[i] + processes[i][1]

# Display results
print("\nProcess\tBurst Time\tWaiting Time\tTurnaround Time")

for i in range(n):
    print(processes[i][0], "\t", processes[i][1],
          "\t\t", wt[i], "\t\t", tat[i])

# Calculate averages
avg_wt = sum(wt) / n
avg_tat = sum(tat) / n

print("\nAverage Waiting Time:", avg_wt)
print("Average Turnaround Time:", avg_tat)
