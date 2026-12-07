package org.example;

public class Transfer {
    public static double fee(double amount) {
        if (amount < 10 || amount > 100_000) {
            throw new IllegalArgumentException(
                    "Amount must be between 10 and 100000"
            );
        }
            double percentageFee = amount * 0.005;
            return Math.max(5.0, percentageFee);
    }
}
