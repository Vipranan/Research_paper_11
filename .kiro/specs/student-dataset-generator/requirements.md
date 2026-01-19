# Requirements Document

## Introduction

This document specifies the requirements for a Student Dataset Generator that creates CSV files containing randomly generated student data with Indian-style names and various scoring metrics.

## Glossary

- **Generator**: The system component that creates random student data
- **CSV_File**: Comma-separated values file format for data output
- **Student_Record**: A single row of data containing student information and scores
- **Score_Metric**: A numerical value between 1 and 10 representing a student attribute

## Requirements

### Requirement 1: Generate Student Dataset

**User Story:** As a data analyst, I want to generate a dataset of student records, so that I can use realistic test data for analysis and testing purposes.

#### Acceptance Criteria

1. WHEN the Generator is invoked, THE Generator SHALL create exactly 3000 Student_Records
2. WHEN creating Student_Records, THE Generator SHALL assign sequential index values from 1 to 3000
3. WHEN the Generator completes, THE Generator SHALL output data in CSV format with UTF-8 encoding
4. THE CSV_File SHALL include a header row with column names
5. THE Generator SHALL output only the CSV content without explanations, JSON, markdown, or code blocks

### Requirement 2: Generate Student Names

**User Story:** As a data analyst, I want realistic Indian-style student names, so that the dataset reflects authentic demographic patterns.

#### Acceptance Criteria

1. WHEN generating a Student_Record, THE Generator SHALL create a student_name field containing a full name
2. THE Generator SHALL format student names as first name followed by last name
3. THE Generator SHALL use realistic Indian naming conventions for both first and last names

### Requirement 3: Generate Score Metrics

**User Story:** As a data analyst, I want multiple scoring dimensions for each student, so that I can analyze different aspects of student performance.

#### Acceptance Criteria

1. WHEN generating a Student_Record, THE Generator SHALL create a consistency_score field with a random value between 1 and 10
2. WHEN generating a Student_Record, THE Generator SHALL create a learnability_score field with a random value between 1 and 10
3. WHEN generating a Student_Record, THE Generator SHALL create a self_learnability_score field with a random value between 1 and 10
4. WHEN generating a Student_Record, THE Generator SHALL create an explorability_score field with a random value between 1 and 10
5. THE Generator SHALL round all Score_Metrics to exactly 2 decimal places

### Requirement 4: CSV Format Compliance

**User Story:** As a data analyst, I want properly formatted CSV output, so that I can import the data into analysis tools without errors.

#### Acceptance Criteria

1. THE CSV_File SHALL use comma as the field delimiter
2. THE CSV_File SHALL include exactly 7 columns: index, student_name, consistency_score, learnability_score, self_learnability_score, explorability_score
3. WHEN a field contains special characters, THE Generator SHALL properly escape the field according to CSV standards
4. THE CSV_File SHALL use UTF-8 encoding for all text content
5. THE CSV_File SHALL contain exactly 3001 lines (1 header + 3000 data rows)
