class Teacher:

    def __init__(self, name):
        self.name = name

        self.availability = [[False for h in range(9)]
                             for d in range(5)]

    def set_available(self, day, hour):
        self.availability[day][hour] = True

    def is_available(self, day, hour):
        return self.availability[day][hour]