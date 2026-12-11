
total_classes = int(input("Enter total number of classes: "))
attended_classes = 0
for i in range(total_classes):
   status = input("Enter attendance (Present/Absent): ")
   if status.lower() == "present":
       attended_classes += 1
attendance_percentage = (attended_classes / total_classes) * 100
print("Attendance Percentage:", attendance_percentage, "%")