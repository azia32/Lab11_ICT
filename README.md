# Digital File Storage & Transfer Estimator

CS-117 Lab 10

## Purpose

This Python program estimates how much storage a set of files needs and how long it takes to upload them. It also calculates the storage needed when you make backup copies.

The program does these calculations:

- Total storage in MB and GB
- Ideal transfer time in seconds and minutes (1 byte = 8 bits, so MB is multiplied by 8 to get megabits)
- Total storage with backup copies in MB and GB

The program asks again if the upload speed is 0 or less. This stops a division-by-zero error.

## How to Run

1. Install Python 3.
2. Open a terminal in the project folder.
3. Run the program:

   ```
   python main.py
   ```

   On some systems, use `python3 main.py`.

4. Enter the values when the program asks for them.

> Change `main.py` to the real name of your Python file.

## Example Input and Output

Input:

```
Enter your name: Ali
Enter number of files: 50
Enter average file size in MB: 4.5
Enter upload speed in Mbps: 20
Enter number of backup copies: 2
```

Output:

```
Student: Ali
Total storage (MB): 225.0
Approx. total storage (GB): 0.2197265625
Ideal transfer time (seconds): 90.0
Ideal transfer time (minutes): 1.5
Storage with backups (MB): 675.0
Storage with backups (GB): 0.6591796875
```

## Author

- Name: YOUR NAME
- Student ID: YOUR ID
- Group: YOUR GROUP
- Course: CS-117
- Institution: NUST
