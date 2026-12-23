class Patient:
    def __init__(self, pid, name, age, gender, phone, address, disease):
        self.pid = pid
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone
        self.address = address
        self.disease = disease

    def to_dict(self):
        return self.__dict__

    def __str__(self):
        return (f"ID: {self.pid} | Name: {self.name} | Age: {self.age} | "
                f"Gender: {self.gender} | Phone: {self.phone} | "
                f"Address: {self.address} | Problem: {self.disease}")


class Doctor:
    def __init__(self, did, name, specialization, phone, fee):
        self.did = did
        self.name = name
        self.specialization = specialization
        self.phone = phone
        self.fee = fee

    def to_dict(self):
        return self.__dict__

    def __str__(self):
        return (f"ID: {self.did} | Dr. {self.name} | {self.specialization} | "
                f"Phone: {self.phone} | Fee: Rs.{self.fee}")


class Appointment:
    def __init__(self, aid, pid, did, date, time, status="Scheduled"):
        self.aid = aid
        self.pid = pid
        self.did = did
        self.date = date
        self.time = time
        self.status = status

    def to_dict(self):
        return self.__dict__
