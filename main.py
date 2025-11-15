class Human:
    def __init__(self, name):
        self.name = name

    def talk(self):
        print(f"{self.name} is talking")

    def visit_doctor(self, doctor):
        print(f"{self.name} goes to see Dr. {doctor.name}")
        doctor.check(self)


class Student(Human):
    def study(self):
        print(f"{self.name} is studying")


class Doctor:
    def __init__(self, name):
        self.name = name

    def check(self, human):
        print(f"Dr. {self.name} is checking {human.name}")


nick = Student("Nick")
ann = Human("Ann")
dr_alex = Doctor("Alex")

nick.talk()
nick.study()
nick.visit_doctor(dr_alex)

ann.talk()
ann.visit_doctor(dr_alex)
