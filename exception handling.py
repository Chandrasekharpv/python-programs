class NegativeValueError(Exception):
    """Custom exception for negative numbers."""
    pass

def calculate_ratio(numerator: str, denominator: str):
    try:
        num = float(numerator)
        den = float(denominator)

        if num < 0 or den < 0:
            raise NegativeValueError("Values must be non-negative.")

        result = num / den

    except ValueError:
        print("Error: Please enter valid numeric strings.")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except NegativeValueError as e:
        print(f"Validation Error: {e}")
    else:
       
        print(f"Success! Ratio = {result:.2f}")
    finally:
        
        print("Execution cleanup complete.\n")

# Test cases
calculate_ratio("10", "2")    # Success + finally
calculate_ratio("10", "0")    # ZeroDivisionError + finally
calculate_ratio("-5", "2")    # NegativeValueError + finally
calculate_ratio("abc", "2")   # ValueError + finally