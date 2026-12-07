disk_size = int(input("Disk size in GB? "))
used = int(input("How many GB are used? "))

percent_used = round(used / disk_size * 100, 1)
free = disk_size - used

print(f"{percent_used}% used, {free} GB free, {free // 4} backups, {free % 4} GB left over.")
