# Deadlock Demonstration Report

## Introduction
This report demonstrates the concept of deadlock in concurrent programming through two Java implementations:
1. `DeadlockTransfer.java` - Shows a deadlock scenario
2. `SafeTransfer.java` - Shows a safe implementation without deadlock

## Deadlock Scenario Analysis
The `DeadlockTransfer.java` program demonstrates a classic deadlock condition where two threads attempt to transfer money between two accounts simultaneously.

### Deadlock Conditions:
1. **Mutual Exclusion**: Only one thread can hold a lock on an account at a time
2. **Hold and Wait**: Thread 1 holds lock on account1 while waiting for account2, while Thread 2 holds lock on account2 while waiting for account1
3. **No Preemption**: Locks cannot be forcibly taken from threads
4. **Circular Wait**: Thread 1 waits for Thread 2, and Thread 2 waits for Thread 1

### Program Flow:
- **Thread 1**: Locks account1 → attempts to lock account2
- **Thread 2**: Locks account2 → attempts to lock account1
- **Result**: Both threads wait indefinitely, causing deadlock

### Expected Output:
```
Thread 1 locking FROM account
Thread 2 locking FROM account
[Program hangs here - deadlock occurs]
```

## Safe Implementation Analysis
The `SafeTransfer.java` program prevents deadlock by implementing a consistent locking order strategy.

### Key Prevention Technique:
- Always lock accounts in the same order based on their hash codes
- This eliminates the circular wait condition
- If both threads follow the same locking order, deadlock cannot occur

### Program Flow:
- Both threads determine the same locking order (account with lower hash code first)
- **Thread 1**: account1 → account2
- **Thread 2**: account1 → account2 (same order)
- **Result**: No circular wait, program completes successfully

### Expected Output:
```
Thread 1 locking first account
Thread 2 locking first account
Thread 1 locking second account
Thread 1 transferring money
Thread 2 locking second account
Thread 2 transferring money
```

## Comparison and Conclusion
The key difference between the two implementations is the locking strategy:

### Deadlock Version:
- Locks accounts in the order they are received as parameters
- Creates potential for circular wait
- Results in program hanging

### Safe Version:
- Implements consistent locking order based on hash codes
- Eliminates circular wait condition
- Allows program to complete successfully

This demonstration clearly shows how proper synchronization techniques can prevent deadlock in concurrent applications, ensuring system reliability and responsiveness.

---
**Author:** din-rasy  
**Date:** January 14, 2026
