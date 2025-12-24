// Bank.java
class Bank {
    private static int balance = 0; // Shared resource

    // Deposit method with synchronization
    public synchronized void deposit() {
        balance += 100;
    }

    // Withdraw method with synchronization
    public synchronized void withdraw() {
        balance -= 100;
    }

    // Method to get the current balance
    public int getValue() {
        return balance;
    }

    // Run method where threads perform deposit and withdraw operations
    public void run() {
        deposit();
        System.out.println("Value for Thread after deposit: " + Thread.currentThread().getName() + " " + getValue());
        withdraw();
        System.out.println("Value for Thread after withdraw: " + Thread.currentThread().getName() + " " + getValue());
    }
}
