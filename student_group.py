from enum import Enum


class StudentGroup:

    class Specialization(Enum):
        AI = 1
        SOFTWARE = 2
        NETWORKS = 3

    def __init__(self, year, specialization, group_number):
        self.year = year
        self.specialization = specialization
        self.group_number = group_number