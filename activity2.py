class vehicle:
    def __init__(self,name,max_speed,mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(vehicle):
    pass
Bus = Bus("school volvo",180,12)
print ('vehicle name:',Bus.name,'speed:', Bus.max_speed,'mileage:',Bus.mileage)
      