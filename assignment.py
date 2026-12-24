class Assignment:

    def __init__(self, lecture, room, day, start_hour):
        self.lecture = lecture
        self.room = room
        self.day = day
        self.start_hour = start_hour

    def get_end_hour(self):
        return self.start_hour + self.lecture.duration