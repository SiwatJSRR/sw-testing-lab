# Lab 02: Basis Path Testing

## 1. Selected Program

Armstrong Number (เลข Armstrong)

โปรแกรมตรวจสอบว่าเลขจำนวนเต็มไม่ติดลบเป็นเลข Armstrong หรือไม่

หลักการทำงาน:
1. รับค่าตัวเลข n
2. นับจำนวนหลักของตัวเลข
3. นำตัวเลขแต่ละหลักมายกกำลังด้วยจำนวนหลัก
4. นำผลลัพธ์ทั้งหมดมาบวกกัน
5. หากผลรวมเท่ากับตัวเลขเดิม จะแสดงว่าเป็น Armstrong Number
   หากไม่เท่ากัน จะแสดงว่าไม่ใช่ Armstrong Number

ตัวอย่าง:
153 = 1³ + 5³ + 3³ = 153
ดังนั้น 153 เป็น Armstrong Number

## 2. Control Flow Graph (CFG)

กำหนดหมายเลข Node ดังนี้

1. Start
2. Input n และกำหนดค่าเริ่มต้น
3. ตรวจสอบ temp > 0
4. คำนวณ digit และ sum
5. ลดค่าของ temp
6. ตรวจสอบ sum == n
7. แสดงผล Armstrong Number
8. แสดงผล Not Armstrong Number
9. End

```mermaid
flowchart TD
    A([1 Start]) --> B[2 Input n, digits, temp = n, sum = 0]
    B --> C{3 temp > 0?}
    C -- True --> D[4 digit = temp % 10, sum += digit ^ digits]
    D --> E[5 temp = temp // 10]
    E --> C
    C -- False --> F{6 sum == n?}
    F -- True --> G[7 Armstrong Number]
    F -- False --> H[8 Not Armstrong Number]
    G --> I([9 End])
    H --> I
```

## 3. Cyclomatic Complexity

### Method 1: V(G) = E - N + 2

E = จำนวน Edge = 10

N = จำนวน Node = 9

V(G) = 10 - 9 + 2

**V(G) = 3**

### Method 2: V(G) = D + 1

D = จำนวน Decision Node = 2

ได้แก่
- Node 3: temp > 0
- Node 6: sum == n

V(G) = 2 + 1

**V(G) = 3**

### Method 3: V(G) = R

R = จำนวน Region = 3

**V(G) = 3**

สรุปค่า Cyclomatic Complexity ทั้ง 3 วิธีเท่ากับ 3

## 4. Independent Paths

จำนวนเส้นทางอิสระ = 3 เส้นทาง

### Path 1

1 → 2 → 3(False) → 6(True) → 7 → 9

เป็นเส้นทางที่ไม่เข้าสู่ Loop และผลรวมเท่ากับเลขที่รับเข้ามา

### Path 2

1 → 2 → 3(True) → 4 → 5 → 3(False) → 6(True) → 7 → 9

เป็นเส้นทางที่เข้าสู่ Loop หนึ่งครั้ง และผลรวมเท่ากับเลขที่รับเข้ามา

### Path 3

1 → 2 → 3(True) → 4 → 5 → 3(True) → 4 → 5 → 3(False) → 6(False) → 8 → 9

เป็นเส้นทางที่เข้าสู่ Loop สองครั้ง และผลรวมไม่เท่ากับเลขที่รับเข้ามา

## 5. Test Cases

| Test Case | Input | Expected Result | Path |
|---|---:|---|---|
| TC01 | 0 | Armstrong Number | Path 1 |
| TC02 | 1 | Armstrong Number | Path 2 |
| TC03 | 10 | Not Armstrong Number | Path 3 |
| TC04 | 153 | Armstrong Number | Additional Test |

### อธิบาย Test Cases

**TC01: Input = 0**

จำนวนหลัก = 1

Loop ไม่ทำงาน เพราะ temp = 0

sum = 0

sum == n เป็นจริง

ผลลัพธ์: Armstrong Number

**TC02: Input = 1**

จำนวนหลัก = 1

1¹ = 1

sum = 1

sum == n เป็นจริง

ผลลัพธ์: Armstrong Number

**TC03: Input = 10**

จำนวนหลัก = 2

1² + 0² = 1

sum = 1

sum != n

ผลลัพธ์: Not Armstrong Number

**TC04: Input = 153**

จำนวนหลัก = 3

1³ + 5³ + 3³ = 153

sum == n เป็นจริง

ผลลัพธ์: Armstrong Number