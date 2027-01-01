from teacher import Teacher
from room import Room
from student_group import StudentGroup
from lecture import Lecture
from schedule import Schedule


t1 = Teacher("Ahmad")
t2 = Teacher("Ali")
t3 = Teacher("Sara")

r1 = Room("A1", Room.RoomType.LECTURE_HALL)
r2 = Room("A2", Room.RoomType.LECTURE_HALL)
lab = Room("Lab1", Room.RoomType.LAB)

teachers = [t1, t2, t3]
rooms = [r1, r2, lab]

for d in range(5):
    for h in range(9):
        for teacher in teachers:
            teacher.set_available(d, h)

        for room in rooms:
            room.set_available(d, h)


g1 = StudentGroup(4, StudentGroup.Specialization.AI, 1)
g2 = StudentGroup(4, StudentGroup.Specialization.AI, 2)
g3 = StudentGroup(4, StudentGroup.Specialization.SOFTWARE, 1)
g4 = StudentGroup(4, StudentGroup.Specialization.NETWORKS, 1)


l1 = Lecture("AI Search", 2,
             Lecture.LectureType.THEORETICAL,
             t1, [g1, g2])

l2 = Lecture("Economics", 2,
             Lecture.LectureType.THEORETICAL,
             t2, [g1, g2, g3, g4])

l3 = Lecture("Engineering 1", 2,
             Lecture.LectureType.THEORETICAL,
             t3, [g3])

l4 = Lecture("Engineering 1", 2,
             Lecture.LectureType.THEORETICAL,
             t3, [g1, g2, g4])

l5 = Lecture("Python", 2,
             Lecture.LectureType.PRACTICAL,
             t1, [g1])

l6 = Lecture("Python", 2,
             Lecture.LectureType.PRACTICAL,
             t1, [g2])

lectures = [l1, l2, l3, l4, l5, l6]

schedule = Schedule()

print("Testing Constraints:\n")

print("Valid assignment:",
      schedule.add_assignment(l1, r1, 0, 0))

print("Duplicate lecture:",
      schedule.add_assignment(l1, r1, 1, 0))

print("Teacher conflict:",
      schedule.has_teacher_conflict(l5, 0, 0))

print("Room conflict:",
      schedule.has_room_conflict(r1, 0, 0, 2))

print("Student conflict:",
      schedule.has_student_conflict(l2, 0, 0))

print("Wrong room type:",
      schedule.can_assign(l5, r2, 1, 0))

print("Outside working hours:",
      schedule.can_assign(l2, r2, 1, 8))

print("Different student groups:",
      schedule.add_assignment(l3, r2, 0, 0))

print("Assignments:", len(schedule.assignments))

print("Room conflict:",
      schedule.has_room_conflict(r2, 0, 0, 2))

print("Teacher conflict:",
      schedule.has_teacher_conflict(l3, 0, 0))

print("\nSchedule complete:",
      schedule.is_complete(lectures))

print("\nFinal Schedule:\n")

schedule.print_schedule()