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

```text
src/
├── main/java/org/example/Transfer.java
└── test/java/org/example/TransferTest.java
output/pdf/
└── practical-8-transfer-fee-testing-report.pdf
```

## Report

The report for Practical Work No. 8 is available here: [Practical Work 8 Report](output/pdf/practical-8-transfer-fee-testing-report.pdf).

The current report documents the implemented fee rule and its three tests. Parameterized boundary tests and the Mockito-based transfer service remain outside the current implementation scope.
