# Implementation Plan: Student Dataset Generator

## Overview

This plan implements a Python script that generates a CSV file with 3000 randomly generated student records. The implementation follows a simple pipeline approach with name generation, score generation, and CSV output modules.

## Tasks

- [x] 1. Set up project structure and name lists
  - Create Python script file `generate_students.py`
  - Define lists of common Indian first names (50+ names)
  - Define lists of common Indian last names (50+ names)
  - Set up random seed for reproducibility (optional)
  - _Requirements: 2.3_

- [x] 2. Implement name generation
  - [x] 2.1 Create `generate_indian_name()` function
    - Randomly select one first name from the first names list
    - Randomly select one last name from the last names list
    - Return formatted string "FirstName LastName"
    - _Requirements: 2.1, 2.2, 2.3_

  - [ ]* 2.2 Write property test for name generation
    - **Property 6: Name Field Populated**
    - **Property 7: Indian Name Lists**
    - **Validates: Requirements 2.1, 2.2, 2.3**

- [x] 3. Implement score generation
  - [x] 3.1 Create `generate_score()` function
    - Generate random float between 1.0 and 10.0
    - Round to exactly 2 decimal places
    - Return the rounded value
    - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

  - [ ]* 3.2 Write property test for score generation
    - **Property 4: All Score Fields Within Range**
    - **Property 5: Score Precision**
    - **Validates: Requirements 3.1, 3.2, 3.3, 3.4, 3.5**

- [x] 4. Implement CSV output functions
  - [x] 4.1 Create CSV writing utilities
    - Implement `escape_csv_field(value)` function for proper CSV escaping
    - Implement `write_csv_header()` function to output header row
    - Implement `write_csv_row(index, name, scores)` function to output data row
    - Use Python's csv module or manual formatting with proper escaping
    - _Requirements: 4.1, 4.2, 4.3, 4.4_

  - [ ]* 4.2 Write property test for CSV escaping
    - **Property 9: CSV Field Escaping**
    - **Validates: Requirements 4.3**

- [x] 5. Implement main generation logic
  - [x] 5.1 Create `generate_dataset()` main function
    - Output CSV header with column names
    - Loop from index 1 to 3000
    - For each iteration: generate name, generate 4 scores, output CSV row
    - Ensure UTF-8 encoding for output
    - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5_

  - [x] 5.2 Add script entry point
    - Add `if __name__ == "__main__":` block
    - Call `generate_dataset()`
    - Ensure output goes to stdout only (no extra text)
    - _Requirements: 1.5_

- [x] 6. Checkpoint - Run manual test
  - Execute script and redirect output to a file
  - Verify file contains 3001 lines
  - Verify CSV format is valid
  - Ask user if any issues arise

- [ ]* 7. Write comprehensive property tests
  - [ ]* 7.1 Write property test for record count
    - **Property 1: Exact Record Count**
    - **Validates: Requirements 1.1, 4.5**

  - [ ]* 7.2 Write property test for sequential indices
    - **Property 2: Sequential Index Values**
    - **Validates: Requirements 1.2**

  - [ ]* 7.3 Write property test for CSV format validity
    - **Property 3: Valid CSV Format**
    - **Property 8: Correct Column Structure**
    - **Validates: Requirements 1.3, 4.2, 4.4**

  - [ ]* 7.4 Write property test for pure CSV output
    - **Property 10: Pure CSV Output**
    - **Validates: Requirements 1.5**

- [ ]* 8. Write unit tests for edge cases
  - Test name generation with empty lists (error case)
  - Test CSV escaping with names containing commas, quotes, newlines
  - Test score rounding edge cases (e.g., 1.005, 9.995)
  - _Requirements: 2.3, 3.5, 4.3_

- [x] 9. Final checkpoint - Ensure all tests pass
  - Run all property tests (minimum 100 iterations each)
  - Run all unit tests
  - Verify script produces valid output
  - Ask user if any questions arise

## Notes

- Tasks marked with `*` are optional and can be skipped for faster MVP
- Python's `random` module will be used for random generation
- Python's `csv` module or manual string formatting can be used for CSV output
- Property tests will use the Hypothesis library
- Each property test will run with minimum 100 iterations
- The script outputs directly to stdout for easy redirection
