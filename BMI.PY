def calculate_bmi(weight_kg, height_m):
    """Calculates the Body Mass Index (BMI)."""
    try:
        bmi = weight_kg / (height_m ** 2)
        return round(bmi, 2)
    except ZeroDivisionError:
        return None

def get_bmi_category(bmi):
    """Returns the health category based on the BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "normalweight"
    elif 25.0 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("--- Welcome to the BMI Calculator ---")
    
    try:
        # Prompt user for input
        weight = float(input("Enter your weight in kilograms (e.g., 70): "))
        height = float(input("Enter your height in meters (e.g., 1.75): "))
        
        # Calculate BMI
        bmi = calculate_bmi(weight, height)
        
        if bmi is None:
            print("Error: Height cannot be zero.")
            return
            
        # Get category
        category = get_bmi_category(bmi)
        
        # Display results
        print("\n--- Results ---")
        print(f"Your BMI is: {bmi}")
        print(f"Health Category: {category}")
        
    except ValueError:
        print("Invalid input. Please enter numbers only for weight and height.")

if __name__ == "__main__":
    main()