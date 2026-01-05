import threading

# Semaphores for ordering
after_H = threading.Semaphore(0)
after_E = threading.Semaphore(0)
after_L1 = threading.Semaphore(0)
after_L2 = threading.Semaphore(0)

# Shared output list to capture result (optional)
output = []

def print_H():
    print("H", end="", flush=True)
    output.append("H")
    after_H.release()       # Signal E can proceed

def print_E():
    after_H.acquire()       # Wait for H
    print("E", end="", flush=True)
    output.append("E")
    after_E.release()       # Signal L1 can proceed

def print_L1():
    after_E.acquire()       # Wait for E
    print("L", end="", flush=True)
    output.append("L")
    after_L1.release()      # Signal L2 can proceed

def print_L2():
    after_L1.acquire()      # Wait for L1
    print("L", end="", flush=True)
    output.append("L")
    after_L2.release()      # Signal O can proceed

def print_O():
    after_L2.acquire()
    print("O", end="", flush=True)
    output.append("O")
    print()  # newline

# Main
if __name__ == "__main__":
    # Create threads
    t1 = threading.Thread(target=print_H)
    t2 = threading.Thread(target=print_E)
    t3 = threading.Thread(target=print_L1)
    t4 = threading.Thread(target=print_L2)
    t5 = threading.Thread(target=print_O)

    # Start in any order (synchronization enforces sequence)
    t1.start()
    t2.start()
    t3.start()
    t4.start()
    t5.start()

    # Wait for all
    t1.join()
    t2.join()
    t3.join()
    t4.join()
    t5.join()

    # Verify output
    result = ''.join(output)
    print(f"Output: '{result}'")
    assert result == "HELLO", f"Expected 'HELLO', got '{result}'"
    print(" Correct! Printed 'HELLO' exactly once in order.")