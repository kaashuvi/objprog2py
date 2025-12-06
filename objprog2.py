#Activity 1

class Employee:
    def __init__(self): #constructor
        print("Employee created")
        
        def __del__(self): #destructor
            print("Descructor called. Employee deleted")
obj = Employee()
del obj
        