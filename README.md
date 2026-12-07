# Transfer Fee Testing

A Java project for practicing unit testing with JUnit 5 and dependency isolation with Mockito. The current implementation covers the transfer-fee rule for assignment variant 4.

## Business rule

A transfer amount must be between **UAH 10.00 and UAH 100,000.00**, inclusive. The fee is **0.5% of the amount**, with a minimum fee of **UAH 5.00**.

```text
fee(amount) = max(5.00, amount * 0.005)
```

Amounts outside the supported range are rejected with `IllegalArgumentException`.

## Current test coverage

`TransferTest` contains three unit tests:

- calculates a percentage-based fee for UAH 2,000;
- rejects an amount below the minimum (UAH 9.99);
- applies the minimum fee at the lower valid boundary (UAH 10.00).

The suite was also checked against a deliberately incorrect percentage coefficient (`0.004`). The calculation test failed with an expected value of `10.0` and an actual value of `8.0`. The correct coefficient (`0.005`) was restored, and all three tests passed again.

## Technology stack

- Java 21
- Apache Maven
- JUnit Jupiter
- Mockito JUnit Jupiter
- Maven Surefire

## Run the tests

From the project root, run:

```bash
mvn test
```

Maven writes the detailed Surefire test report to `target/surefire-reports/`.

## Project layout

- `src/main/java/org/example/Transfer.java`
- `src/test/java/org/example/TransferTest.java`
