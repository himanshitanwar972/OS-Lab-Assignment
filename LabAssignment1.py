class Process:
    def __init__(self, pid, at, bt):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.ct = 0
        self.tat = 0
        self.wt = 0


def take_input():
    processes = []
    n = int(input("Enter number of processes: "))

    for i in range(n):
        print(f"\nProcess {i+1}")
        pid = input("Enter PID: ")
        at = int(input("Enter Arrival Time: "))
        bt = int(input("Enter Burst Time: "))
        processes.append(Process(pid, at, bt))

    return processes


def display(processes):
    print("\nPID\tAT\tBT")
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}")


# FCFS Scheduling
def fcfs(processes):
    processes.sort(key=lambda x: x.at)
    time = 0
    gantt = []

    for p in processes:
        if time < p.at:
            time = p.at

        time += p.bt
        p.ct = time
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt

        gantt.append((p.pid, p.ct))

    return processes, gantt


# SJF Scheduling (Non-preemptive)
def sjf(processes):
    n = len(processes)
    completed = 0
    time = 0
    visited = [False] * n
    gantt = []

    while completed < n:
        idx = -1
        min_bt = float('inf')

        for i in range(n):
            if processes[i].at <= time and not visited[i]:
                if processes[i].bt < min_bt:
                    min_bt = processes[i].bt
                    idx = i

        if idx == -1:
            time += 1
            continue

        p = processes[idx]
        time += p.bt

        p.ct = time
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt

        visited[idx] = True
        completed += 1

        gantt.append((p.pid, p.ct))

    return processes, gantt


def display_result(processes):
    print("\nPID\tAT\tBT\tCT\tTAT\tWT")
    for p in processes:
        print(f"{p.pid}\t{p.at}\t{p.bt}\t{p.ct}\t{p.tat}\t{p.wt}")


def gantt_chart(gantt):
    print("\nGantt Chart:")

    # Top bar
    for pid, _ in gantt:
        print(f"| {pid} ", end="")
    print("|")

    # Time line
    print("0", end="")
    for _, ct in gantt:
        print(f"\t{ct}", end="")
    print()


def averages(processes):
    n = len(processes)
    avg_wt = sum(p.wt for p in processes) / n
    avg_tat = sum(p.tat for p in processes) / n

    print(f"\nAverage Waiting Time: {avg_wt}")
    print(f"Average Turnaround Time: {avg_tat}")


# ================= MAIN =================
processes = take_input()

print("\n--- Input Processes ---")
display(processes)

# FCFS
fcfs_processes = [Process(p.pid, p.at, p.bt) for p in processes]
fcfs_result, fcfs_gantt = fcfs(fcfs_processes)

print("\n--- FCFS Result ---")
display_result(fcfs_result)
gantt_chart(fcfs_gantt)
averages(fcfs_result)

# SJF
sjf_processes = [Process(p.pid, p.at, p.bt) for p in processes]
sjf_result, sjf_gantt = sjf(sjf_processes)

print("\n--- SJF Result ---")
display_result(sjf_result)
gantt_chart(sjf_gantt)
averages(sjf_result)