import java.util.*;

/**
 * Bank Account System
 * Handles deposits, withdrawals, transfers, and transaction history.
 * Good for testing boundary values, error conditions, and concurrency.
 */
public class BankAccount {

    private String accountId;
    private String ownerName;
    private double balance;
    private double dailyWithdrawLimit;
    private double withdrawnToday;
    private boolean frozen;
    private List<String> transactions;

    public BankAccount(String accountId, String ownerName, double initialBalance) {
        if (accountId == null || accountId.isBlank())
            throw new IllegalArgumentException("Account ID is required");
        if (ownerName == null || ownerName.isBlank())
            throw new IllegalArgumentException("Owner name is required");
        if (initialBalance < 0)
            throw new IllegalArgumentException("Initial balance cannot be negative");

        this.accountId = accountId.trim();
        this.ownerName = ownerName.trim();
        this.balance = initialBalance;
        this.dailyWithdrawLimit = 500.0;
        this.withdrawnToday = 0.0;
        this.frozen = false;
        this.transactions = new ArrayList<>();
        transactions.add("OPEN: Initial balance $" + String.format("%.2f", initialBalance));
    }

    public double getBalance() {
        return balance;
    }

    public boolean isFrozen() {
        return frozen;
    }

    public void freezeAccount() {
        this.frozen = true;
        transactions.add("FREEZE: Account frozen");
    }

    public void unfreezeAccount() {
        this.frozen = false;
        transactions.add("UNFREEZE: Account unfrozen");
    }

    public void deposit(double amount) {
        if (frozen) throw new IllegalStateException("Account is frozen");
        if (amount <= 0) throw new IllegalArgumentException("Deposit must be positive");
        if (amount > 50000) throw new IllegalArgumentException("Single deposit limit is $50,000");

        balance += amount;
        transactions.add("DEPOSIT: +$" + String.format("%.2f", amount));
    }

    public void withdraw(double amount) {
        if (frozen) throw new IllegalStateException("Account is frozen");
        if (amount <= 0) throw new IllegalArgumentException("Withdrawal must be positive");
        if (amount > balance) throw new IllegalArgumentException("Insufficient funds");

        if (withdrawnToday + amount > dailyWithdrawLimit) {
            throw new IllegalArgumentException(
                "Daily withdrawal limit exceeded. Remaining: $" +
                String.format("%.2f", dailyWithdrawLimit - withdrawnToday)
            );
        }

        balance -= amount;
        withdrawnToday += amount;
        transactions.add("WITHDRAW: -$" + String.format("%.2f", amount));
    }

    public void transfer(BankAccount target, double amount) {
        if (target == null) throw new IllegalArgumentException("Target account is null");
        if (target.accountId.equals(this.accountId))
            throw new IllegalArgumentException("Cannot transfer to same account");

        this.withdraw(amount);
        target.deposit(amount);
        this.transactions.add("TRANSFER_OUT: -$" + String.format("%.2f", amount) + " to " + target.accountId);
        target.transactions.add("TRANSFER_IN: +$" + String.format("%.2f", amount) + " from " + this.accountId);
    }

    public List<String> getTransactionHistory() {
        return Collections.unmodifiableList(transactions);
    }

    public void resetDailyLimit() {
        this.withdrawnToday = 0.0;
    }
}
