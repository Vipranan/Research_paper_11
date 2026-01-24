#!/usr/bin/env python3
"""
Student Dataset Generator
Generates a CSV file with 100000 randomly generated student records.
"""

import random

# Set random seed for reproducibility (optional)
# random.seed(42)

# Common Indian first names (50+ names)
FIRST_NAMES = [
    "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun",
    "Sai", "Arnav", "Ayaan", "Krishna", "Ishaan",
    "Shaurya", "Atharv", "Advik", "Pranav", "Reyansh",
    "Muhammad", "Siddharth", "Samar", "Vedant", "Aadhya",
    "Ananya", "Pari", "Anika", "Ira", "Myra",
    "Sara", "Anvi", "Diya", "Aarohi", "Navya",
    "Angel", "Pari", "Saanvi", "Avni", "Riya",
    "Kiara", "Shanaya", "Ishita", "Tanvi", "Khushi",
    "Prisha", "Anushka", "Kavya", "Pihu", "Aadhira",
    "Siya", "Nisha", "Meera", "Pooja", "Shreya",
    "Divya", "Neha", "Priya", "Anjali", "Sneha"
]

# Common Indian last names (50+ names)
LAST_NAMES = [
    "Sharma", "Verma", "Patel", "Kumar", "Singh",
    "Gupta", "Reddy", "Rao", "Nair", "Iyer",
    "Joshi", "Desai", "Mehta", "Shah", "Agarwal",
    "Banerjee", "Chatterjee", "Mukherjee", "Das", "Ghosh",
    "Malhotra", "Kapoor", "Khanna", "Chopra", "Bhatia",
    "Sethi", "Arora", "Sinha", "Jain", "Agrawal",
    "Pandey", "Mishra", "Tiwari", "Dubey", "Shukla",
    "Saxena", "Yadav", "Chauhan", "Rajput", "Thakur",
    "Pillai", "Menon", "Krishnan", "Narayanan", "Bose",
    "Dutta", "Sengupta", "Roy", "Bhattacharya", "Kulkarni",
    "Deshpande", "Joshi", "Patil", "Pawar", "Jadhav"
]


def generate_indian_name():
    """
    Generate a random Indian-style full name.
    
    Returns:
        str: Full name in "FirstName LastName" format
    """
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    return f"{first_name} {last_name}"


def generate_score():
    """
    Generate a random score between 1.0 and 10.0, rounded to 2 decimal places.
    
    Returns:
        float: Random score value
    """
    score = random.uniform(1.0, 10.0)
    return round(score, 2)


def escape_csv_field(value):
    """
    Properly escape a CSV field according to CSV standards.
    
    Fields containing commas, quotes, or newlines are quoted.
    Internal quotes are escaped by doubling them.
    
    Args:
        value: The field value to escape (will be converted to string)
    
    Returns:
        str: Properly escaped CSV field
    """
    value_str = str(value)
    
    # Check if field needs quoting (contains comma, quote, or newline)
    needs_quoting = ',' in value_str or '"' in value_str or '\n' in value_str or '\r' in value_str
    
    if needs_quoting:
        # Escape internal quotes by doubling them
        escaped_value = value_str.replace('"', '""')
        return f'"{escaped_value}"'
    
    return value_str


def write_csv_header():
    """
    Output the CSV header row to stdout.
    """
    print("index,student_name,consistency_score,learnability_score,self_learnability_score,explorability_score")


def write_csv_row(index, name, scores):
    """
    Output a single CSV data row to stdout.
    
    Args:
        index (int): The student index (1-3000)
        name (str): The student's full name
        scores (list): List of 4 score values [consistency, learnability, self_learnability, explorability]
    """
    # Escape the name field (may contain special characters)
    escaped_name = escape_csv_field(name)
    
    # Format scores to ensure 2 decimal places
    formatted_scores = [f"{score:.2f}" for score in scores]
    
    # Build the row
    row = f"{index},{escaped_name},{','.join(formatted_scores)}"
    print(row)


def generate_dataset():
    """
    Main function to generate the complete student dataset.
    Outputs CSV data directly to stdout.
    """
    # Output CSV header
    write_csv_header()
    
    # Generate 100000 student records with sequential indices from 1 to 100000
    for index in range(1, 100001):
        # Generate student name
        name = generate_indian_name()
        
        # Generate 4 scores
        consistency_score = generate_score()
        learnability_score = generate_score()
        self_learnability_score = generate_score()
        explorability_score = generate_score()
        
        scores = [consistency_score, learnability_score, self_learnability_score, explorability_score]
        
        # Output CSV row
        write_csv_row(index, name, scores)


if __name__ == "__main__":
    generate_dataset()
