public class DeadlockTransfer {
    private static final Object account1 = new Object();
    private static final Object account2 = new Object();
    
    public static void main(String[] args) {
        Thread thread1 = new Thread(() -> {
            transferMoney(account1, account2, 1);
        });
        
        Thread thread2 = new Thread(() -> {
            transferMoney(account2, account1, 2);
        });
        
        thread1.start();
        thread2.start();
    }
    
    private static void transferMoney(Object fromAccount, Object toAccount, int threadId) {
        synchronized (fromAccount) {
            System.out.println("Thread " + threadId + " locking FROM account");
            
            try {
                Thread.sleep(100);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
            
            synchronized (toAccount) {
                System.out.println("Thread " + threadId + " locking TO account");
                System.out.println("Thread " + threadId + " transferring money");
            }
        }
    }
}
