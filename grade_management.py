```python
# Hail Private School Management System
# Student Grade Management

total = 0
number_of_students = int(input("Enter number of students: "))

for student in range(1, number_of_students + 1):

    print("Student", student)
    mark = float(input("Enter student mark: "))

    while mark < 0 or mark > 100:
        print("Invalid mark! Enter a mark between 0 and 100.")
        mark = float(input("Enter student mark again: "))

    total = total + mark

average = total / number_of_students

print("Total marks:", total)
print("Average marks:", average)
```

### 2.2.3 Algorithm Explanation

The program starts by setting the total marks to zero. The user enters the number of students. A `for` loop is used to enter marks for each student.

A `while` loop checks whether the entered mark is below 0 or above 100. If the mark is invalid, the program asks the user to enter it again. When a valid mark is entered, it is added to the total.

Finally, the program calculates and displays the average mark.

**Assumption:** The number of students must be greater than zero. This program assumes the user enters numeric values.

### 2.2.4 Control Flow Graph

The following control flow graph represents the main execution steps of the program.

```text
           (1) START
                |
                v
       (2) Enter number
          of students
                |
                v
       (3) FOR loop
       More students?
          /       \
        Yes        No
         |          |
         v          v
   (4) Enter mark  (9) Calculate
         |             average
         v                |
   (5) Mark invalid?      v
       /       \       (10) Display
     Yes        No       results
      |          |          |
      v          |          v
 (6) Enter mark  |        (11) END
     again       |
      |          |
      └----->(5) |
                 |
                 v
          (7) Add mark
          to total
                 |
                 └-----> (3)
```

**Explanation of the graph:**

- Nodes 1–2: Start and receive the number of students.
- Node 3: Repeat the process for each student.
- Node 5: Check whether the mark is invalid.
- Node 6: Request a new mark if the entered mark is invalid.
- Node 7: Add the valid mark to the total.
- Nodes 9–11: Calculate the average, display the results and finish.

### 2.2.5 Cyclomatic Complexity Calculation

Cyclomatic complexity measures the number of independent paths through a program.

The formula is:

\[
V(G)=E-N+2P
\]

Where:

- E = Number of edges.
- N = Number of nodes.
- P = Number of connected components.

For this program, the number of decision nodes is two:

1. The `for` loop condition.
2. The `while` loop condition.

Therefore:

\[
V(G)=D+1
\]

\[
V(G)=2+1=\boxed{3}
\]

**Result:** The cyclomatic complexity is 3. This means that three independent paths are required for basic path testing.

### 2.2.6 Independent Paths for Testing

| Path | Execution | Test purpose |
|---|---|---|
| Path 1 | Start → Enter number → Skip loop → Calculate → End | Check loop termination. |
| Path 2 | Start → Enter number → Enter valid mark → Add mark → Calculate → End | Check valid mark processing. |
| Path 3 | Start → Enter number → Enter invalid mark → Request again → Enter valid mark → Add mark → Calculate → End | Check invalid mark handling. |

The paths will help identify errors in the program and confirm that valid and invalid marks are handled correctly.

