from collections import deque
def round_robin(processes, quantum):
    if quantum <= 0:
        print("Invalid time quantum")
        return
    if not processes:
        print("No processes available")
        return
    queue = deque(processes)
    current_time = 0
    print("Round Robin Scheduling")
    while queue:
        pid, burst_time = queue.popleft()
        execution_time = min(quantum, burst_time)
        current_time += execution_time
        burst_time -= execution_time
        print(pid, "executed for", execution_time,
              "seconds | Current time:", current_time)
        if burst_time > 0:
            queue.append((pid, burst_time))
            print("Remaining time:", burst_time)
        else:
            print(pid, "Completed")
    print("\nAll processes completed")
    print("Total CPU Time:", current_time)
processes = [
    ("P1", 5),
    ("P2", 3),
    ("P3", 1)
]
quantum = 2
round_robin(processes, quantum)