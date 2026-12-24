from teacher import Teacher
from room import Room
from student_group import StudentGroup
from lecture import Lecture
from schedule import Schedule


schedule = Schedule()

# إنشاء المدرسين
t1 = Teacher("Ahmad")
t2 = Teacher("Ali")

# إنشاء القاعات
r1 = Room("A1", Room.RoomType.LECTURE_HALL)
r2 = Room("A2", Room.RoomType.LECTURE_HALL)
lab = Room("Lab1", Room.RoomType.LAB)

# تحديد أوقات التوفر
for d in range(5):
    for h in range(9):
        t1.set_available(d, h)
        t2.set_available(d, h)

        r1.set_available(d, h)
        r2.set_available(d, h)
        lab.set_available(d, h)

# إنشاء الفئات الطلابية
g1 = StudentGroup(4, StudentGroup.Specialization.AI, 1)
g2 = StudentGroup(4, StudentGroup.Specialization.AI, 2)

# إنشاء المحاضرات
l1 = Lecture("Math", 2,
             Lecture.LectureType.THEORETICAL,
             t1, [g1, g2])

l2 = Lecture("AI", 2,
             Lecture.LectureType.THEORETICAL,
             t2, [g1, g2])

l3 = Lecture("Java", 2,
             Lecture.LectureType.PRACTICAL,
             t1, [g2])

# Test 1: إضافة محاضرة صحيحة
print("Test 1:", schedule.add_assignment(l1, r1, 0, 0))

# Test 2: منع تكرار المحاضرة
print("Test 2:", schedule.add_assignment(l1, r1, 1, 0))

# Test 3: منع تعارض الطلاب
print("Test 3:", schedule.add_assignment(l2, r2, 0, 0))

# Test 4: منع وضع العملي بمدرج
print("Test 4:", schedule.add_assignment(l3, r2, 1, 0))
l4 = Lecture("Python", 2,
             Lecture.LectureType.PRACTICAL,
             t1, [])

print("Test 5:", schedule.add_assignment(l4, lab, 0, 0))

l5 = Lecture("Networks", 2,
             Lecture.LectureType.THEORETICAL,
             t2, [])

print("Test 6:", schedule.add_assignment(l5, r1, 0, 0))

print("Test 7:", schedule.add_assignment(l2, r2, 1, 8))

schedule.remove_assignment()

print("Test 8:")
print("Assignments:", len(schedule.assignments))
print("Teacher free:", t1.can_book(0, 0, 2))
print("Room free:", r1.can_book(0, 0, 2))

print("Test 9:", schedule.add_assignment(l1, r1, 0, 0))
# طباعة الجدول
schedule.print_schedule()