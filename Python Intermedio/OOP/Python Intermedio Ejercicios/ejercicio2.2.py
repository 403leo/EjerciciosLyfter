class Person():
    def __init__(self,name):
        self.name = name

class Bus():

    def __init__(self):
        self.max_passengers = 45
        self.current_amount_passengers = 38
        self.passengers_list = []

    def add_passengers(self, person):
        if len(self.passengers_list) >= self.max_passengers:
            print("You cannot add more passengers, the maximum amount is fullfilled")
        else:
            self.passengers_list.append(person)
            print(f"{person.name} has been added to the bus")

    # Method that drop off passengers
    def drop_off_passengers(self, chosed_passenger, person):
        # loop the list until the passenger is found
        for person in self.passengers_list:

            if person.name == chosed_passenger:
                self.passengers_list.remove(person)
                print(f"{person.name} has left the bus")

                # If the passengers is located, it returns 



    # Method that add passengers until the maximum is fullfilled
my_bus = Bus()

person1 = Person("Leo")
person2 = Person("Tom")

my_bus.add_passengers(person1)
my_bus.add_passengers(person2)

print(len(my_bus.passengers_list))

# drop off a passengers
my_bus.drop_off_passengers("Leo", person1)

print(len(my_bus.passengers_list))
