from assignment import Assignment
from lecture import Lecture
from room import Room


class Schedule:

    def __init__(self):
        self.assignments = []

    def get_assignments(self):
        return list(self.assignments)

    # التحقق من تعارض الطلاب
    def has_student_conflict(self, lecture, day, start_hour):

        end_hour = start_hour + lecture.duration

        for a in self.assignments:

            if a.day != day:
                continue

            if (start_hour < a.get_end_hour()
                    and a.start_hour < end_hour):

                for g1 in lecture.groups:

                    for g2 in a.lecture.groups:

                        if (g1.year == g2.year
                                and g1.specialization == g2.specialization
                                and g1.group_number == g2.group_number):

                            return True

        return False

    # التحقق من تكرار المحاضرة
    def is_assigned(self, lecture):

        for a in self.assignments:

            if a.lecture is lecture:
                return True

        return False

    # التحقق من جميع القيود
    def can_assign(self, lecture, room, day, start_hour):

        duration = lecture.duration

        if duration not in (2, 3):
            return False

        if self.is_assigned(lecture):
            return False

        if (lecture.type == Lecture.LectureType.THEORETICAL
                and room.type != Room.RoomType.LECTURE_HALL):
            return False

        if (lecture.type == Lecture.LectureType.PRACTICAL
                and room.type != Room.RoomType.LAB):
            return False

        if not lecture.teacher.can_book(day, start_hour, duration):
            return False

        if not room.can_book(day, start_hour, duration):
            return False

        if self.has_student_conflict(lecture, day, start_hour):
            return False

        return True

    # إضافة المحاضرة وحجز الموارد
    def add_assignment(self, lecture, room, day, start_hour):

        if not self.can_assign(lecture, room, day, start_hour):
            return False

        duration = lecture.duration

        if not lecture.teacher.book(day, start_hour, duration):
            return False

        if not room.book(day, start_hour, duration):

            lecture.teacher.unbook(day, start_hour, duration)
            return False

        a = Assignment(lecture, room, day, start_hour)

        self.assignments.append(a)

        return True

    # حذف آخر تعيين وفك الحجز
    def remove_assignment(self):

        if not self.assignments:
            return

        a = self.assignments.pop()

        day = a.day
        start_hour = a.start_hour
        duration = a.lecture.duration

        a.lecture.teacher.unbook(day, start_hour, duration)

        a.room.unbook(day, start_hour, duration)

    # التحقق من اكتمال الجدول
    def is_complete(self, lectures):

        if len(self.assignments) != len(lectures):
            return False

        for lecture in lectures:

            if not self.is_assigned(lecture):
                return False

        return True

    # طباعة الجدول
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