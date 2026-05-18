# Deadlock Detection and Recovery Simulator

def detect_deadlock(processes, available, allocation, request):
    n = len(processes)
    m = len(available)

    finish = [False] * n
    work = available.copy()
    safe_sequence = []

    while True:
        found = False
        for i in range(n):
            if not finish[i]:
                if all(request[i][j] <= work[j] for j in range(m)):
                    for j in range(m):
                        work[j] += allocation[i][j]
                    finish[i] = True
                    safe_sequence.append(processes[i])
                    found = True
        if not found:
            break

    deadlocked = []
    for i in range(n):
        if not finish[i]:
            deadlocked.append(processes[i])

    return deadlocked, safe_sequence


def recover_deadlock(deadlocked, allocation, processes):
    print("\nRecovery Process:")
    for p in deadlocked:
        print(f"Terminating process {p} to recover resources.")


# Example Input
processes = ["P0", "P1", "P2", "P3"]

available = [3, 3, 2]

allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1]
]

request = [
    [0, 0, 0],
    [2, 0, 2],
    [0, 0, 0],
    [1, 0, 0]
]

# Run Detection
deadlocked, safe_seq = detect_deadlock(processes, available, allocation, request)

print("Safe Sequence:", safe_seq)

if deadlocked:
    print("Deadlocked Processes:", deadlocked)
    recover_deadlock(deadlocked, allocation, processes)
else:
    print("No Deadlock Detected")