#Phần 1:
#Trace code: chương trình thực thi theo thứ tự từ trên xuống dưới
# B1: kiểm tra điều kiện if heart_rate > 100: do đã đáp ứng điều kiện này nên khối lệnh if được thực thi:
# print("Priority: YELLOW - Abnormal. Monitor closely.")
# B2: Vì if đầu tiên đã đúng nên toàn bộ các khối elif và else phía dưới sẽ bị bỏ qua.

# Cấu trúc if-elif-else hoạt động theo nguyên tắc:
# Chương trình kiểm tra các điều kiện từ trên xuống dưới.
# Khi gặp điều kiện đầu tiên đúng (True) thì:
# thực thi khối lệnh tương ứng,
# bỏ qua toàn bộ các elif và else còn lại

# Lỗi logic nằm ở thứ tự điều kiện do để heart_rate > 100 trước nên mệnh đề này đúng và chương trình luôn dừng ở mức yellow
# Phần sửa lỗi:
print("- EMERGENCY TRIAGE SYSTEM -")
heart_rate = int(input("Enter patient's heart rate (bpm): "))
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
print("Triage process completed.")