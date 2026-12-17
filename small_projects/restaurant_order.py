from abc import ABC, abstractmethod

class RestaurantOrder(ABC):
    def __init__(self, title, food):
        self.title = title
        self.food = food
        self._is_ordered = False

    @property
    def is_ordered(self):
        return self._is_ordered

    @is_ordered.setter
    def is_ordered(self, value):
        if not isinstance(value, bool):
            raise ValueError("value must be True or False.")
        self._is_ordered = value

    @abstractmethod
    def order(self):
        pass

    def cancel_order(self):
        self.is_ordered = False
        print(f"{self.title} order has been cancelled.")


class Starter(RestaurantOrder):
    def order(self):
        if self.is_ordered:
            print(f"{self.title} is already ordered.")
        else:
            self.is_ordered = True
            print(f"{self.title} has been placed as order.")


class MainCourse(RestaurantOrder):
    def order(self):
        if self.is_ordered:
            print(f"{self.title} is already ordered.")
        else:
            self.is_ordered = True
            print(f"{self.title} has been ordered.")


class Dessert(RestaurantOrder):
    def __init__(self, title, food, duration_minutes):
        super().__init__(title, food)
        self.duration_minutes = duration_minutes

    def order(self):
        if self.is_ordered:
            print(f"{self.title} is already ordered.")
        else:
            self.is_ordered = True
            print(f"{self.title} has been ordered. Please wait {self.duration_minutes} minutes.")


a1 = Starter("Gyoza", "Asian")
a1.order()
a1.order()

b1 = MainCourse("Miso Ramen", "Asian")
b1.order()

c1 = Dessert("Mochi", "Asian", 10)
c1.order()
print(c1.is_ordered)
c1.cancel_order()
print(c1.is_ordered)