# Design Document: Student Dataset Generator

## Overview

The Student Dataset Generator is a command-line utility that generates a CSV file containing 3000 randomly generated student records. Each record includes an index, an Indian-style name, and four scoring metrics. The system prioritizes simplicity and direct CSV output without additional formatting or explanations.

## Architecture

The system follows a simple pipeline architecture:

1. **Data Generation Layer**: Creates random student records with appropriate constraints
2. **Name Generation Module**: Generates realistic Indian-style names
3. **Score Generation Module**: Generates random scores within specified ranges
4. **CSV Output Module**: Formats and outputs data as valid CSV

The generator will be implemented as a single-execution script that outputs directly to stdout, allowing users to redirect output to a file.

## Components and Interfaces

### 1. Name Generator

**Purpose**: Generate realistic Indian-style full names

**Interface**:
- `generate_indian_name() -> string`: Returns a full name in "FirstName LastName" format

**Implementation Details**:
- Maintains lists of common Indian first names (both male and female)
- Maintains list of common Indian last names
- Randomly selects one first name and one last name
- Combines them with a space separator

### 2. Score Generator

**Purpose**: Generate random score values within specified constraints

**Interface**:
- `generate_score() -> float`: Returns a random float between 1.0 and 10.0, rounded to 2 decimal places

**Implementation Details**:
- Uses random number generation to produce values in range [1.0, 10.0]
- Rounds result to exactly 2 decimal places
- Each score is independently generated

### 3. Student Record Generator

**Purpose**: Create a complete student record with all required fields

**Interface**:
- `generate_student_record(index: int) -> StudentRecord`: Returns a complete student record

**Data Structure**:
```
StudentRecord:
  - index: integer
  - student_name: string
  - consistency_score: float
  - learnability_score: float
  - self_learnability_score: float
  - explorability_score: float
```

### 4. CSV Writer

**Purpose**: Format and output student records as CSV

**Interface**:
- `write_csv_header() -> void`: Outputs CSV header row
- `write_csv_row(record: StudentRecord) -> void`: Outputs a single CSV row
- `escape_csv_field(value: string) -> string`: Properly escapes fields containing special characters

**Implementation Details**:
- Uses comma as delimiter
- Quotes fields containing commas, quotes, or newlines
- Escapes quotes by doubling them
- Outputs UTF-8 encoded text

### 5. Main Generator

**Purpose**: Orchestrate the generation process

**Interface**:
- `generate_dataset() -> void`: Main entry point that generates and outputs the complete dataset

**Flow**:
1. Output CSV header
2. Loop from index 1 to 3000:
   - Generate student record
   - Output CSV row
3. Exit

## Data Models

### Student Record
```
{
  index: integer (1-3000),
  student_name: string (format: "FirstName LastName"),
  consistency_score: float (1.00-10.00, 2 decimal places),
  learnability_score: float (1.00-10.00, 2 decimal places),
  self_learnability_score: float (1.00-10.00, 2 decimal places),
  explorability_score: float (1.00-10.00, 2 decimal places)
}
```

### Name Lists
- First names: Array of 50+ common Indian first names
- Last names: Array of 50+ common Indian last names

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property 1: Exact Record Count
*For any* execution of the generator, the output SHALL contain exactly 3000 student records (3001 total lines including header)
**Validates: Requirements 1.1, 4.5**

### Property 2: Sequential Index Values
*For any* generated dataset, the index values SHALL be sequential integers from 1 to 3000 with no gaps or duplicates
**Validates: Requirements 1.2**

### Property 3: Valid CSV Format
*For any* generated output, the content SHALL be parseable as valid CSV with UTF-8 encoding
**Validates: Requirements 1.3, 4.4**

### Property 4: All Score Fields Within Range
*For any* student record, all score fields (consistency_score, learnability_score, self_learnability_score, explorability_score) SHALL have values between 1.0 and 10.0 inclusive
**Validates: Requirements 3.1, 3.2, 3.3, 3.4**

### Property 5: Score Precision
*For any* student record, all score fields SHALL be rounded to exactly 2 decimal places
**Validates: Requirements 3.5**

### Property 6: Name Field Populated
*For any* student record, the student_name field SHALL contain a non-empty string with at least two words (first and last name)
**Validates: Requirements 2.1, 2.2**

### Property 7: Indian Name Lists
*For any* generated student name, both the first name and last name SHALL come from predefined lists of Indian names
**Validates: Requirements 2.3**

### Property 8: Correct Column Structure
*For any* row in the generated CSV, there SHALL be exactly 7 fields in the order: index, student_name, consistency_score, learnability_score, self_learnability_score, explorability_score
**Validates: Requirements 4.2**

### Property 9: CSV Field Escaping
*For any* student name containing special characters (commas, quotes, newlines), the field SHALL be properly escaped according to CSV standards (quoted and internal quotes doubled)
**Validates: Requirements 4.3**

### Property 10: Pure CSV Output
*For any* generated output, the content SHALL not contain markdown code blocks, JSON formatting, or explanatory text—only valid CSV data
**Validates: Requirements 1.5**

## Error Handling

Since this is a data generation utility with no external inputs or dependencies, error handling is minimal:

1. **Random Number Generation Failure**: If the random number generator fails, the program should exit with an error message
2. **Output Stream Failure**: If writing to stdout fails, the program should exit with an error message
3. **Invalid Configuration**: If name lists are empty or malformed, the program should exit with an error message before generation begins

The generator does not need to handle:
- Invalid user input (no user input is accepted)
- File I/O errors (output goes to stdout, user handles redirection)
- Network errors (no network operations)

## Testing Strategy

### Unit Tests

Unit tests will verify specific examples and edge cases:

1. **Name Generation**: Test that names are properly formatted with first and last name
2. **Score Generation**: Test that scores are within range and have correct precision
3. **CSV Escaping**: Test specific cases of names with commas, quotes, and newlines
4. **Header Format**: Test that the header row contains the correct column names

### Property-Based Tests

Property-based tests will verify universal properties across many generated datasets. Each test will run a minimum of 100 iterations to ensure comprehensive coverage.

1. **Property 1 Test**: Generate dataset, count lines, verify equals 3001
2. **Property 2 Test**: Generate dataset, parse indices, verify sequential 1-3000
3. **Property 3 Test**: Generate dataset, parse as CSV, verify no parsing errors
4. **Property 4 Test**: Generate dataset, parse all scores, verify all in range [1.0, 10.0]
5. **Property 5 Test**: Generate dataset, parse all scores, verify all have exactly 2 decimal places
6. **Property 6 Test**: Generate dataset, parse all names, verify all non-empty with 2+ words
7. **Property 7 Test**: Generate dataset, parse all names, verify all components in predefined lists
8. **Property 8 Test**: Generate dataset, parse rows, verify all have exactly 7 fields
9. **Property 9 Test**: Generate names with special characters, verify proper CSV escaping
10. **Property 10 Test**: Generate dataset, verify output contains no markdown/JSON/explanations

### Testing Framework

The implementation will use a property-based testing library appropriate for the chosen programming language:
- Python: Hypothesis
- JavaScript/TypeScript: fast-check
- Java: jqwik
- Other languages: appropriate PBT library

Each property test will be tagged with a comment referencing its design property:
```
# Feature: student-dataset-generator, Property 1: Exact Record Count
```

### Test Execution

- All tests should pass before the feature is considered complete
- Property tests should run with minimum 100 iterations each
- Unit tests should cover edge cases not easily captured by properties
- Both unit and property tests are required for comprehensive validation
