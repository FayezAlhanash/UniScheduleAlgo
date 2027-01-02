from assignment import Assignment
from lecture import Lecture
from room import Room

class Schedule:

    def __init__(self):
        self.assignments = []

    def get_assignments(self):
        return list(self.assignments)

    def copy(self):
        new_schedule = Schedule()
        new_schedule.assignments = list(self.assignments)
        return new_schedule

    def get_all_states(self, lectures, rooms):

        states = []

        for lecture in lectures:

            if self.is_assigned(lecture):
                continue

            for day in range(5):

                for hour in range(9):

                    for room in rooms:

                        if self.can_assign(lecture, room, day, hour):

                            new_schedule = self.copy()

                            new_schedule.add_assignment(
                                lecture, room, day, hour
                            )

                            states.append(new_schedule)

            break

        return states

    def is_overlap(self, a, day, start_hour, duration):

        if a.day != day:
            return False

        end_hour = start_hour + duration

        return (
            start_hour < a.get_end_hour()
            and a.start_hour < end_hour
        )

    def has_teacher_conflict(self, lecture, day, start_hour):

        for a in self.assignments:

            if a.lecture.teacher is not lecture.teacher:
                continue

            if self.is_overlap(
                a,
                day,
                start_hour,
                lecture.duration
            ):
                return True

        return False

    def has_room_conflict(self, room, day, start_hour, duration):

        for a in self.assignments:

            if a.room is not room:
                continue

            if self.is_overlap(a, day, start_hour, duration):
                return True

        return False

    def has_student_conflict(self, lecture, day, start_hour):

        for a in self.assignments:

            if not self.is_overlap(
                a,
                day,
                start_hour,
                lecture.duration
            ):
                continue

            for g1 in lecture.groups:

                for g2 in a.lecture.groups:

                    if (
                        g1.year == g2.year
                        and g1.specialization == g2.specialization
                        and g1.group_number == g2.group_number
                    ):
                        return True

        return False

    def is_assigned(self, lecture):

        for a in self.assignments:

            if a.lecture is lecture:
                return True

        return False

    def can_assign(self, lecture, room, day, start_hour):

        duration = lecture.duration

        if duration not in (2, 3):
            return False

        if not 0 <= day < 5:
            return False

        if start_hour < 0 or start_hour + duration > 9:
            return False

        if self.is_assigned(lecture):
            return False

        if (
            lecture.type == Lecture.LectureType.THEORETICAL
            and room.type != Room.RoomType.LECTURE_HALL
        ):
            return False

        if (
            lecture.type == Lecture.LectureType.PRACTICAL
            and room.type != Room.RoomType.LAB
        ):
            return False

        for hour in range(start_hour, start_hour + duration):

            if not lecture.teacher.is_available(day, hour):
                return False

            if not room.is_available(day, hour):
                return False

        if self.has_teacher_conflict(lecture, day, start_hour):
            return False

        if self.has_room_conflict(room, day, start_hour, duration):
            return False

        if self.has_student_conflict(lecture, day, start_hour):
            return False

        return True

    def add_assignment(self, lecture, room, day, start_hour):

        if not self.can_assign(lecture, room, day, start_hour):
            return False

        a = Assignment(lecture, room, day, start_hour)

        self.assignments.append(a)

        return True

    def remove_assignment(self):

        if not self.assignments:
            return

        self.assignments.pop()

    def is_complete(self, lectures):

        if len(self.assignments) != len(lectures):
            return False

        for lecture in lectures:

            if not self.is_assigned(lecture):
                return False

        return True

    def print_schedule(self):

        days = [
            "Sunday",
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday"
        ]

        for a in self.assignments:

            lecture = a.lecture

            print("-------------------------")

            print("Lecture:", lecture.name)
            print("Type:", lecture.type.name)
            print("Teacher:", lecture.teacher.name)
            print("Room:", a.room.name)
            print("Day:", days[a.day])
            print(f"Start: {8 + a.start_hour}:30")
            print(f"End: {8 + a.get_end_hour()}:30")

            for g in lecture.groups:

                print(
                    f"Year: {g.year} | "
                    f"Specialization: {g.specialization.name} | "
                    f"Group: {g.group_number}"
                )

# DFS using Stack

def dfs(initial_schedule, lectures, rooms,stats):

    stack = [initial_schedule]

    while stack:

        current = stack.pop()

        if current.is_complete(lectures):
            return current

        states = current.get_all_states(lectures, rooms)

        for state in states:
            stack.append(state)
            stats["generated"] += 1

    return None

# DFS with Backtracking
def dfs_backtracking(schedule, lectures, rooms,stats):

    if schedule.is_complete(lectures):
        return schedule

    for lecture in lectures:

        if schedule.is_assigned(lecture):
            continue

        for day in range(5):

            for hour in range(9):

                for room in rooms:

                    if schedule.add_assignment(
                        lecture, room, day, hour
                    ):
                        stats["generated"] += 1

                        result = dfs_backtracking(
                            schedule, lectures, rooms, stats
                        )

                        if result is not None:
                            return result

                        schedule.remove_assignment()

        break

    return None