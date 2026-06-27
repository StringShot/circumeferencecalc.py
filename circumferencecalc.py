print("This script will work out the circumference of a circle")
import math

def calculate_circumference(radius):
    """Calculate the circumference of a circle given its radius."""
    if radius < 0:
        raise ValueError("Radius cannot be negative.")
    return 2 * math.pi * radius

def main():
    try:
        # Get user input
        radius_input = input("Enter the radius of the circle: ").strip()
        
        # Validate numeric input
        radius = float(radius_input)
        
        # Calculate circumference
        circumference = calculate_circumference(radius)
        
        # Display result with 2 decimal places
        print(f"The circumference of the circle is: {circumference:.2f}cm")
    
    except ValueError as e:
        print(f"Error: {e}. Please enter a valid non-negative number.")

if __name__ == "__main__":
    main()
