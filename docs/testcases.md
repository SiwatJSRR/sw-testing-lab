# Test Cases: Armstrong Number

| Test Case | Input | Expected Result | Independent Path |
|---|---:|---|---|
| TC01 | 0 | Armstrong Number | Path 1 |
| TC02 | 1 | Armstrong Number | Path 2 |
| TC03 | 10 | Not Armstrong Number | Path 3 |
| TC04 | 153 | Armstrong Number | Additional Test |
| TC05 | 9474 | Armstrong Number | Additional Test |

## Test Case Details

### TC01: Input = 0
- Number of digits = 1
- Loop is not executed
- Sum = 0
- Expected: Armstrong Number

### TC02: Input = 1
- Number of digits = 1
- 1^1 = 1
- Sum = 1
- Expected: Armstrong Number

### TC03: Input = 10
- Number of digits = 2
- 1^2 + 0^2 = 1
- Sum = 1
- Expected: Not Armstrong Number

### TC04: Input = 153
- Number of digits = 3
- 1^3 + 5^3 + 3^3 = 153
- Expected: Armstrong Number

### TC05: Input = 9474
- Number of digits = 4
- 9^4 + 4^4 + 7^4 + 4^4 = 9474
- Expected: Armstrong Number