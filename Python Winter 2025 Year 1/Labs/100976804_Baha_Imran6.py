#Baha Imran
#100976804

class BasicCalculator:
    #initialize attributes
    def __init__(self, value1, value2, operation):
        self.value1 = value1
        self.value2 = value2
        self.operation = operation
        if self.operation == "+":
            self.result = self.value1 + self.value2
        elif self.operation == "-":
            self.result = self.value1 - self.value2
        elif self.operation == "*":
            self.result = self.value1 * self.value2
        elif self.operation == "/":
            self.result = self.value1 / self.value2
    def __str__(self):
        return f"{self.value1} {self.operation} {self.value2} = {self.result}"
    
    def __add__(self, other):
        return self.result + other.result
    def __sub__(self, other):
        return self.result - other.result
    

class AdvancedCalculator(BasicCalculator):
    def __eq__(self, other):
        return self.result == other.result
    def __lt__(self, other):
        return self.result < other.result


# Testing the class
calc1 = BasicCalculator(20, 3, "/")
print(calc1)

calc2 = BasicCalculator(90, 27, "-")
print(calc2)

print("--Testing Magic methods below--")

# Testing __add__
print(calc1 + calc2)

# Testing __sub__
print(calc1 - calc2)

# Testing the class
adv_calc_1 = AdvancedCalculator(12, 12, "/")
print(adv_calc_1)

basic_calc_2 = BasicCalculator(90, 10, "+")
print(basic_calc_2)

print("--Testing Magic methods below--")

print(adv_calc_1 == basic_calc_2)
print(adv_calc_1 < basic_calc_2)
