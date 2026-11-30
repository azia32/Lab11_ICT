# CS-117 Lab 10 - Digital File Storage & Transfer Estimator

# --- Input ---
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))

# Ask again until the speed is more than 0 (a speed of 0 would divide by zero)
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
while upload_speed_mbps <= 0:
    print("Upload speed must be more than 0. Try again.")
    upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

number_of_backup_copies = int(input("Enter number of backup copies: "))

# --- Processing ---
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

# 1 byte = 8 bits, so MB must be multiplied by 8 to get megabits
total_megabits = total_mb * 8

# Mbps = megabits per second, so megabits / speed gives seconds
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# Challenge: storage for the original files plus the backup copies
total_with_backups_mb = total_mb * (1 + number_of_backup_copies)
total_with_backups_gb = total_with_backups_mb / 1024

# --- Output ---
print("Student:", student_name)
print(f"Total storage (MB): {total_mb:.2f}")
print(f"Approx. total storage (GB): {total_gb:.2f}")
print(f"Ideal transfer time (seconds): {transfer_seconds:.2f}")
print(f"Ideal transfer time (minutes): {transfer_minutes:.2f}")
print(f"Storage with backups (MB): {total_with_backups_mb:.2f}")
print(f"Storage with backups (GB): {total_with_backups_gb:.2f}")