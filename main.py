from teacher import Teacher
from room import Room
from student_group import StudentGroup
from lecture import Lecture
from schedule import Schedule, dfs, dfs_backtracking
import time
import tracemalloc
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

for d in range(5):
    for h in range(9):
        t2.availability[d][h] = False

t2.set_available(0, 0)
t2.set_available(0, 1)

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

# 1. Measure execution time
schedule = Schedule()
stats = {"generated": 0}

start = time.perf_counter()
result = dfs(schedule, lectures, rooms, stats)
elapsed = time.perf_counter() - start

# 2. Measure memory usage
schedule2 = Schedule()
stats2 = {"generated": 0}

tracemalloc.start()
result2 = dfs(schedule2, lectures, rooms, stats2)
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

# 3. Print results
print(f"Elapsed time: {elapsed:.6f} seconds")
print(f"Current memory: {current / 10**6:.4f} MB")
print(f"Peak memory: {peak / 10**6:.4f} MB")
print(f"States generated: {stats['generated']}")

if result is not None:
    print("Solution found")
    result.print_schedule()
else:
    print("No solution found")