# create class
class vehicle:

          # create init method
     def __init__(self, max_speed, mileage):
          
                  # bind the argument
          self.max_speed  = max_speed
          self.mileage = mileage

# Object Creation
modelX = vehicle(240, 18)


# Acess the variables inside the init method
print("Model Max Speed:" , modelX.max_speed)
print("Model  Mileage:" , modelX.mileage)