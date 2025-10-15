


def convert_temperature(temp, unit):
    """Convert temperature between Fahrenheit and Celsius."""
    if unit == 'F':
        # Convert Fahrenheit to Celsius
        converted = (temp - 32) * 5/9
        return round(converted, 2)
    elif unit == 'C':
        # Convert Celsius to Fahrenheit
        converted = (temp * 9/5) + 32
        return round(converted, 2)
    else:
        return "Invalid unit! Please use 'F' for Fahrenheit or 'C' for Celsius."

# Example usage:
print(convert_temperature(100, 'C'))  # Output: 212.0 (Celsius → Fahrenheit)
print(convert_temperature(212, 'F'))  # Output: 100.0 (Fahrenheit → Celsius)


#Explanation:

#if unit == 'F': Converts Fahrenheit → Celsius
#elif unit == 'C': Converts Celsius → Fahrenheit
#round(value, 2): Rounds the result to 2 decimal places
# Returns an error message if the input unit is invalid

