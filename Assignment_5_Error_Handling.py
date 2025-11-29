"""
Student Record Processing System
Demonstrates comprehensive error handling using try-except-finally blocks
"""

# Part 1: Student Record Processor (50 points)
def process_student_record(student_dict):
    """
    Process a single student record with comprehensive error handling.
    
    Args:
        student_dict: Dictionary with 'name', 'score', and 'attendance' keys
        
    Returns:
        Dictionary with processed student data including final grade
        
    Raises:
        KeyError: If required fields are missing
        ValueError: If data validation fails
    """
    try:
        # Validate that all required fields are present
        name = student_dict['name']
        score_str = student_dict['score']
        attendance_str = student_dict['attendance']
        
        # Convert score to integer and validate
        try:
            score = int(score_str)
        except ValueError:
            raise ValueError(f"Invalid score format for {name}: '{score_str}' cannot be converted to integer")
        
        if not (0 <= score <= 100):
            raise ValueError(f"Score out of range for {name}: {score} (must be 0-100)")
        
        # Convert attendance to float and validate
        try:
            attendance = float(attendance_str)
        except ValueError:
            raise ValueError(f"Invalid attendance format for {name}: '{attendance_str}' cannot be converted to number")
        
        if not (0 <= attendance <= 100):
            raise ValueError(f"Attendance out of range for {name}: {attendance} (must be 0-100)")
        
        # Calculate final grade (70% score + 30% attendance)
        final_grade = score * 0.7 + attendance * 0.3
        
        # Return processed data
        return {
            'name': name,
            'score': score,
            'attendance': attendance,
            'final_grade': round(final_grade, 2)
        }
        
    except KeyError as e:
        # Handle missing required fields
        missing_field = str(e).strip("'")
        raise KeyError(f"Missing required field: {missing_field}")
    
    finally:
        # Always executed, regardless of success or failure
        print(f"Processing completed for record")


# Part 2: Batch Processing (30 points)
def process_class_records(student_list):
    """
    Process multiple student records and track successes/failures.
    
    Args:
        student_list: List of student record dictionaries
        
    Returns:
        Dictionary containing processing summary and results
    """
    successful_records = []
    failed_records = []
    errors = []
    
    print("\n" + "="*60)
    print("BATCH PROCESSING STARTED")
    print("="*60)
    
    for idx, student in enumerate(student_list):
        record_num = idx + 1
        print(f"\nProcessing Record #{record_num}...")
        
        try:
            # Attempt to process the student record
            processed_student = process_student_record(student)
            successful_records.append(processed_student)
            print(f"✓ SUCCESS: {processed_student['name']} processed successfully")
            
        except KeyError as e:
            # Handle missing field errors
            error_msg = f"Record #{record_num}: KeyError - {str(e)}"
            errors.append(error_msg)
            failed_records.append(student)
            print(f"✗ FAILED: {error_msg}")
            
        except ValueError as e:
            # Handle validation errors
            error_msg = f"Record #{record_num}: ValueError - {str(e)}"
            errors.append(error_msg)
            failed_records.append(student)
            print(f"✗ FAILED: {error_msg}")
            
        except Exception as e:
            # Catch any unexpected errors
            error_msg = f"Record #{record_num}: Unexpected error - {str(e)}"
            errors.append(error_msg)
            failed_records.append(student)
            print(f"✗ FAILED: {error_msg}")
    
    # Create summary dictionary
    summary = {
        'total_records': len(student_list),
        'successful_records': len(successful_records),
        'failed_records': len(failed_records),
        'processed_students': successful_records,
        'errors': errors
    }
    
    print("\n" + "="*60)
    print("BATCH PROCESSING COMPLETED")
    print("="*60)
    
    return summary


# Part 3: Safe Calculator (20 points)
def calculate_class_average(grades):
    """
    Calculate average of grades with comprehensive error handling.
    
    Args:
        grades: List of numeric grade values
        
    Returns:
        Average grade or None if error occurs
    """
    try:
        # Attempt to calculate the average
        if not grades:  # Check for empty list
            raise ZeroDivisionError("Cannot calculate average of empty grade list")
        
        # Check for non-numeric values
        total = 0
        for grade in grades:
            try:
                total += float(grade)
            except (TypeError, ValueError):
                raise TypeError(f"Non-numeric value found in grades: {grade}")
        
        average = total / len(grades)
        
    except ZeroDivisionError as e:
        print(f"ERROR: {str(e)}")
        return None
        
    except TypeError as e:
        print(f"ERROR: {str(e)}")
        return None
        
    else:
        # Only executes if no exceptions were raised
        print("Calculation successful")
        return round(average, 2)
        
    finally:
        # Always executes
        print("Average calculation completed")


# BONUS: Grade with Division (10 extra points)
def grade_with_division(total_score, num_assignments):
    """
    Calculate average score per assignment with nested error handling.
    
    Args:
        total_score: Total points earned
        num_assignments: Number of assignments
        
    Returns:
        Average score per assignment
        
    Raises:
        ValueError: If total_score is negative
    """
    try:
        # Outer try: Validate total_score
        if total_score < 0:
            raise ValueError("Total score cannot be negative")
        
        try:
            # Inner try: Attempt division
            average = total_score / num_assignments
            print(f"Average per assignment: {average:.2f}")
            return round(average, 2)
            
        except ZeroDivisionError:
            print("ERROR: Number of assignments cannot be zero")
            return None
            
        except TypeError:
            print("ERROR: Invalid data type - both parameters must be numeric")
            return None
            
    except ValueError as e:
        print(f"VALIDATION ERROR: {str(e)}")
        raise  # Re-raise the exception to caller


# ============================================================
# TEST CASES AND DEMONSTRATIONS
# ============================================================

def run_tests():
    """Run comprehensive tests demonstrating error handling."""
    
    print("\n" + "#"*60)
    print("# TESTING STUDENT RECORD PROCESSOR")
    print("#"*60)
    
    # Test data with various error scenarios
    test_students = [
        {'name': 'Alice Johnson', 'score': '85', 'attendance': '90'},
        {'name': 'Bob Smith', 'score': 'ninety', 'attendance': '88'},  # Invalid score
        {'name': 'Carol White', 'score': '150', 'attendance': '95'},  # Score out of range
        {'score': '75', 'attendance': '80'},  # Missing name
        {'name': 'Dave Brown', 'score': '78', 'attendance': '92.5'},
        {'name': 'Eve Davis', 'score': '92', 'attendance': '-10'},  # Invalid attendance
        {'name': 'Frank Miller', 'score': '88', 'attendance': '85.5'}
    ]
    
    # Process all records
    results = process_class_records(test_students)
    
    # Display summary
    print("\n" + "="*60)
    print("PROCESSING SUMMARY")
    print("="*60)
    print(f"Total Records: {results['total_records']}")
    print(f"Successful: {results['successful_records']}")
    print(f"Failed: {results['failed_records']}")
    
    print("\n--- Successfully Processed Students ---")
    for student in results['processed_students']:
        print(f"  • {student['name']}: Final Grade = {student['final_grade']}")
    
    print("\n--- Errors Encountered ---")
    for error in results['errors']:
        print(f"  • {error}")
    
    # Test calculate_class_average
    print("\n" + "#"*60)
    print("# TESTING CLASS AVERAGE CALCULATOR")
    print("#"*60)
    
    # Extract final grades from successful records
    if results['processed_students']:
        final_grades = [s['final_grade'] for s in results['processed_students']]
        
        print("\n--- Test 1: Valid grades ---")
        avg = calculate_class_average(final_grades)
        if avg:
            print(f"Class Average: {avg}")
    
    print("\n--- Test 2: Empty list ---")
    avg = calculate_class_average([])
    
    print("\n--- Test 3: Non-numeric values ---")
    avg = calculate_class_average([85, 90, 'invalid', 78])
    
    print("\n--- Test 4: Mixed valid grades ---")
    avg = calculate_class_average([95.5, 87, 92.3, 88.7])
    if avg:
        print(f"Average: {avg}")
    
    # Test bonus function
    print("\n" + "#"*60)
    print("# TESTING BONUS: GRADE WITH DIVISION")
    print("#"*60)
    
    print("\n--- Test 1: Valid calculation ---")
    grade_with_division(450, 5)
    
    print("\n--- Test 2: Division by zero ---")
    grade_with_division(450, 0)
    
    print("\n--- Test 3: Type error ---")
    grade_with_division("450", 5)
    
    print("\n--- Test 4: Negative score (raises exception) ---")
    try:
        grade_with_division(-100, 5)
    except ValueError as e:
        print(f"Caught raised exception: {e}")


# Run the test suite
if __name__ == "__main__":
    run_tests()
    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60)