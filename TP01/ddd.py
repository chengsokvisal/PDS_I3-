class EquationCalculator:
    """Create class name EquationCalculator"""
    # Calculates x = (y * z) / (y + z)

    def __init__(self, y, z):
        """"Constructor initializes the values of y and z"""
        self.y = y
        self.z = z

    def calculate_x(self):
        """Create the method to 'calculate x" by using the formula"""
        if self.y == 0: # Alert a message when user input y = 0
            return ValueError("y must not be 0.")
        
        if self.z == 0: # Alert a message when user input z = 0
            return ValueError("z must not be 0.")
        
        if self.y + self.z == 0: # Alert a message when y + z = 0
            return ValueError("y + z must not be 0.") # Can't divide by 0
        
        return (self.y * self.z) / (self.y + self.z)
        """send the calculate result to the caller"""

    def display_result(self):
            """Create method to display x"""
            x = self.calculate_x()
            print(f"x = {x:.{2}f}")  # Display value of x that round with 2 decimals


try:
    # float() raises ValueError if the user types letters
    y = float(input("Enter y: "))
    z = float(input("Enter z: "))
    calculator = EquationCalculator(y, z)
    calculator.display_result()
except ValueError:
    print("Error: please enter valid numbers.")
