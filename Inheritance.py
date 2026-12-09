class Employee:
    def __init__(self, name, age, job):
        self.name = name
        self.age = age
        self.job = job

    def greet(self):
        print(f"Hi, I'm {self.name} and I'm a {self.job}")


class Engineer(Employee):
    def __init__(self, name, age, job, specialization):
        super().__init__(name, age, job)
        self.specialization = specialization

    def build(self):
        print(f"I'm building a {self.specialization}!")


p6 = Engineer("Daryl", 32, "civil engineer", "bridge")
p7 = Engineer("Morgan", 28, "mechanical engineer", "robot")

p6.greet()
p6.build()
p7.greet()
p7.build()