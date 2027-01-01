from enum import Enum


class Room:

    class RoomType(Enum):
        LECTURE_HALL = 1
        LAB = 2

    def __init__(self, name, room_type):
        self.name = name
        self.type = room_type

        self.availability = [[False for h in range(9)]
                             for d in range(5)]

    def set_available(self, day, hour):
        self.availability[day][hour] = True

    def is_available(self, day, hour):
        return self.availability[day][hour]