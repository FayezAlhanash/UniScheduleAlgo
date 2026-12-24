from enum import Enum


class Lecture:

    class LectureType(Enum):
        THEORETICAL = 1
        PRACTICAL = 2

    def __init__(self, name, duration, lecture_type,
                 teacher, groups):

        self.name = name
        self.duration = duration
        self.type = lecture_type
        self.teacher = teacher
        self.groups = list(groups)