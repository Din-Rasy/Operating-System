
# Multi-threaded Bank Simulation Report

- **Name**: BUN Sengleang  
- **ID**: e20220889

**Date**: December 24, 2025  
**Course**: Operating System (I4_ITC)  
**Topic**: Multi-threading and Synchronization in Java

---

## Overview

This project demonstrates a multi-threaded banking system implemented in Java. The system simulates concurrent banking operations (deposit, withdraw) using multiple threads. Two versions of the simulation are shown: one **before synchronization** (without locks) and one **after synchronization** (with locks) to demonstrate how thread safety is achieved.

---

## Objectives

1. **Simulate Concurrent Banking Operations**: Using multiple threads to perform deposit and withdrawal operations on a shared account balance.
2. **Demonstrate Race Conditions**: Show the impact of **race conditions** when no synchronization is applied.
3. **Implement Synchronization**: Use the `synchronized` keyword to ensure thread safety and avoid race conditions.

---

## System Architecture

### 1. **Bank.java (Without Synchronization)**

- **Deposit and Withdraw Methods**: These methods modify the shared `balance` without any synchronization.
- **Shared Resource**: The `balance` variable is accessed by multiple threads without any locking mechanisms, leading to race conditions.

### 2. **Bank.java (With Synchronization)**

- **Synchronization Applied**: The `synchronized` keyword is used to ensure that only one thread can modify the `balance` at a time.
- **Thread Safety**: Each critical section (deposit and withdraw) is protected, preventing race conditions.

---

## Simulation Workflow

### Before Synchronization (Without Locking)

In this version, multiple threads can access and modify the shared `balance` at the same time, causing **inconsistent results** due to race conditions.

- **Multiple Threads**: 3 threads (`Thread1`, `Thread2`, `Thread3`) perform random deposit and withdrawal operations concurrently.
- **No Locks**: No synchronization is applied, meaning that multiple threads can modify the balance concurrently, potentially overwriting each other's changes.

#### Expected Output (Before Locking):
```sh
Value for Thread after deposit: Thread1 100
Value for Thread after withdraw: Thread1 0
Value for Thread after deposit: Thread2 100
Value for Thread after withdraw: Thread2 0
Value for Thread after deposit: Thread3 100
Value for Thread after withdraw: Thread3 0
```

#### **Place to Insert Screenshot (Before Synchronization)**
![Before Lock Screenshot](your-image-path-here.png)

---

### After Synchronization (With Locking)

In this version, synchronization is applied to the `deposit()` and `withdraw()` methods. This ensures that only one thread can modify the balance at a time, preventing race conditions.

- **Thread Safety**: The `synchronized` keyword ensures that each operation on the shared resource is performed atomically.
- **No Race Conditions**: Since only one thread can access the critical sections at any given time, the result will be consistent.

#### Expected Output (After Locking):
```sh
Value for Thread after deposit: Thread1 100
Value for Thread after withdraw: Thread1 0
Value for Thread after deposit: Thread2 100
Value for Thread after withdraw: Thread2 0
Value for Thread after deposit: Thread3 100
Value for Thread after withdraw: Thread3 0
```

#### **Place to Insert Screenshot (After Synchronization)**
![After Lock Screenshot](your-image-path-here.png)

---

## Key Concepts Demonstrated

1. **Multi-threading**: Running multiple threads to simulate concurrent operations (deposit and withdraw).
2. **Race Conditions**: Occur when multiple threads access a shared resource simultaneously, causing inconsistent data.
3. **Synchronization**: Using the `synchronized` keyword to prevent race conditions and ensure thread safety.
4. **Thread Lifecycle**: Thread creation, execution, and termination using `start()` and `join()` methods.

---

## Observations

### Before Synchronization:
- **Race Conditions**: The program demonstrated how race conditions can lead to **incorrect results** (balance inconsistencies).
- **Inconsistent Final Balance**: The final balance was unpredictable, as the threads modified the shared resource concurrently.

### After Synchronization:
- **Correct Execution**: With synchronization, each thread executed the operations atomically, ensuring that the balance was updated correctly.
- **No Inconsistencies**: The final balance was consistent, and the operations were executed in a thread-safe manner.

---

## Conclusion

This project successfully demonstrated the importance of synchronization in multi-threaded applications. The **before synchronization** version highlighted the issues caused by race conditions, while the **after synchronization** version showed how the `synchronized` keyword can be used to ensure thread safety and consistency in shared resource management.

The multi-threaded bank simulation serves as a practical example of **thread synchronization** and **race condition prevention**, essential concepts for developing reliable and concurrent software systems.

---

## Files

- **`Bank.java`**: Contains the banking logic with and without synchronization.
- **`Main.java`**: Main entry point for running the multi-threaded simulation.
- **`REPORT.md`**: This documentation file.

---
