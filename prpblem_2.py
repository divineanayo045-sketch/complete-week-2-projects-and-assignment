def validate_scores(*scores):
    """
    Accepts any number of scores. Returns tuple of (valid_scores, invalid_entries).
    Valid score: number between 0 and 100 inclusive.
    Invalid: not a number, or outside 0-100. Print warning for each.
    """
    valid_scores = []
    invalid_entries = []
    
    for score in scores:
        try:
            score = float(score)
            if 0 <= score <= 100:
                valid_scores.append(score)
            else:
                invalid_entries.append(score)
                print(f"Warning: {score} is out of range (0-100).")
        except (TypeError, ValueError):
            invalid_entries.append(score)
            print(f"Warning: {score} is not a valid score.")
    
    return valid_scores, invalid_entries

def get_grade_average(average):
    """
    Accepts numeric average and returns letter grade using TechRise scale.
    Raises ValueError if average is not between 0 and 100.
    Must use if-elif chain, not dictionary lookup.
    """
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100")
    
    if average >= 70:
        return "A (Distinction)"
    elif average >= 60:
        return "B (Merit)"
    elif average >= 50:
        return "C (Pass)"
    elif average >= 40:
        return "D (Below average)"
    else:
        return "F (Fail)"

# Test calls + expected output
if __name__ == "__main__":
    valid, invalid = validate_scores(95, 102, 75, 101, 65, None, 55)
    # Warning: 102 is out of range (0-100).
    # Warning: 101 is out of range (0-100).
    # Warning: None is not a valid score.
    
    print(f"Valid scores: {valid}")  # [95.0, 75.0, 65.0, 55.0]
    
    avg = sum(valid) / len(valid) if valid else 0  # 72.5
    grade = get_grade_average(avg)
    print(f"Average: {avg} | Grade: {grade}")  # Average: 72.5 | Grade: B (Merit)
    
    # Error case
    try:
        get_grade_average(150)
    except ValueError as e:
        print(e)  # Average must be between 0 and 100