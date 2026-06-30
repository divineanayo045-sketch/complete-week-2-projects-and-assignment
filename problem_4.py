def get_result(name, results_dict):
    """
    Looks up a student's exam result from a dictionary.
    Accepts name case-insensitively.
    Raises KeyError if name is not found.
    """
    name_key = name.strip().title()  # 'john' -> 'John', 'MARY' -> 'Mary'
    
    if name_key not in results_dict:
        raise KeyError(f"Result for {name} not found.")
    
    return results_dict[name_key]

if __name__ == "__main__":
    # Student results database
    exam_results = {
        "John": 78,
        "Mary": 55,
        "Tolu": 89,
        "Aisha": 41
    }
    
    print("Exam Result Lookup System")
    print("Type 'exit' to quit\n")
    
    while True:
        student_name = input("Enter student name: ")
        
        if student_name.lower() == 'exit':
            print("Goodbye!")
            break
        
        try:
            score = get_result(student_name, exam_results)
            print(f"{student_name.title()}'s score: {score}\n")
        except KeyError as e:
            print(f"{e}\n")