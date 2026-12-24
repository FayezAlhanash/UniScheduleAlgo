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

        self.occupied = [[False for h in range(9)]
                         for d in range(5)]

    def set_available(self, day, hour):
        self.availability[day][hour] = True

    def is_available(self, day, hour):
        return self.availability[day][hour]

    def can_book(self, day, start_hour, duration):

        if not 0 <= day < 5:
            return False

        if start_hour < 0 or duration <= 0:
            return False

        if start_hour + duration > 9:
            return False

        for h in range(start_hour, start_hour + duration):

            if not self.availability[day][h]:
                return False

            if self.occupied[day][h]:
                return False

        return True

    def book(self, day, start_hour, duration):

        if not self.can_book(day, start_hour, duration):
            return False

        for h in range(start_hour, start_hour + duration):
            self.occupied[day][h] = True

        return True

    def unbook(self, day, start_hour, duration):

        for h in range(start_hour, start_hour + duration):
            self.occupied[day][h] = False