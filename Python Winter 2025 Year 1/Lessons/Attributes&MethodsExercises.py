#Exercise A

class MathOperations:
   operation_count = 0

   def __init__(self):
      pass

   def add(self, a, b):
      self.operation_count += 1
      return a + b
   @classmethod
   def get_operation_count(cls):
      return cls.operation_count

   @staticmethod
   def iseven(n):
        if n%2 == 0:
            return "Is even"
        elif n%2 == 1:
            return "Is odd"
        else:
            return "Neither (0)" 
operation1 = MathOperations()

print(operation1.add(6,5))
print(operation1.is_even(7))
print(operation1.operation_count)
