package org.example;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

public class TransferTest {

    @Test
    void calculatesPercentageFee() {
        // Given
        double amount = 2_000;

        // When
        double actualFee = Transfer.fee(amount);

        // Then: 0,5% від 2 000 грн = 10 грн
        assertEquals(10.0, actualFee, 1e-9);
    }

    @Test
    void rejectsAmountBelowMinimum() {
        assertThrows(
                IllegalArgumentException.class,
                () -> Transfer.fee(9.99)
        );
    }

    @Test
    void appliesMinimumFee() {
        assertEquals(5.0, Transfer.fee(10), 1e-9);
    }
}
