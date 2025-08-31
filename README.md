# Package Sorting System

A Python package classification system that sorts packages into **STANDARD**, **SPECIAL**, or **REJECTED** categories based on their dimensions and mass.

## Features

- **Smart Package Classification**: Automatically categorizes packages based on size and weight
- **Flexible Thresholds**: Customizable bulky and heavy thresholds
- **Input Validation**: Robust validation for all input parameters
- **Comprehensive Testing**: Full test suite with edge cases and integration tests

## Classification Rules

The system classifies packages according to these rules:

### Bulky Packages
A package is considered **bulky** if:
- Its volume (Width × Height × Length) ≥ 1,000,000 cm³, OR
- Any single dimension ≥ 150 cm

### Heavy Packages
A package is considered **heavy** if:
- Its mass ≥ 20 kg

### Classification Categories
- **STANDARD**: Packages that are neither bulky nor heavy
- **SPECIAL**: Packages that are either bulky OR heavy (but not both)
- **REJECTED**: Packages that are both bulky AND heavy

## Requirements

- Python 3.13
- pytest 8.4.1

## Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Create Virtual Environment
```bash
python3.13 -m venv venv
```

### 3. Activate Virtual Environment

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from sort_function import sort

# Example: Standard package
result = sort(width=50, height=50, length=50, mass=10)
print(result)  # Output: "STANDARD"

# Example: Bulky package (by dimension)
result = sort(width=200, height=30, length=30, mass=15)
print(result)  # Output: "SPECIAL"

# Example: Heavy package
result = sort(width=40, height=40, length=40, mass=25)
print(result)  # Output: "SPECIAL"

# Example: Rejected package (both bulky and heavy)
result = sort(width=200, height=100, length=100, mass=30)
print(result)  # Output: "REJECTED"
```

### Custom Thresholds

```python
# Use custom thresholds
result = sort(
    width=80, 
    height=80, 
    length=80, 
    mass=15,
    bulky_volume_threshold=500000,  # Custom volume threshold
    bulky_dim_threshold=100,        # Custom dimension threshold
    mass_threshold=10               # Custom mass threshold
)
```

### Function Parameters

```python
def sort(
    width: float | int,              # Package width in cm
    height: float | int,             # Package height in cm
    length: float | int,             # Package length in cm
    mass: float | int,               # Package mass in kg
    bulky_volume_threshold: float | int = 1000000,  # Volume threshold in cm³
    bulky_dim_threshold: float | int = 150,         # Dimension threshold in cm
    mass_threshold: float | int = 20                # Mass threshold in kg
) -> str
```

## Running Tests

### Run All Tests
```bash
pytest test_sort_function.py -v
```

### Run Specific Test Classes
```bash
# Test input validation
pytest test_sort_function.py::TestValidateInputs -v

# Test volume calculation
pytest test_sort_function.py::TestGetVolume -v

# Test package sorting logic
pytest test_sort_function.py::TestPackageSorting -v

# Test integration scenarios
pytest test_sort_function.py::TestIntegration -v
```

### Run Tests with Coverage (Optional)
```bash
pytest test_sort_function.py --cov=sort_function -v
```

## Project Structure

```
├── sort_function.py          # Main package sorting logic
├── test_sort_function.py     # Comprehensive test suite
├── requirements.txt          # Project dependencies
└── README.md                # This file
```

## Code Structure

### Main Functions

- **`sort()`**: Main classification function
- **`get_volume()`**: Calculates package volume
- **`validate_inputs()`**: Validates input parameters

### Test Coverage

The test suite includes:
- **Input Validation Tests**: Zero values, negative values, invalid data types
- **Volume Calculation Tests**: Integer, float, and mixed dimensions
- **Classification Tests**: All possible package categories
- **Edge Case Tests**: Boundary conditions and exact thresholds
- **Integration Tests**: Realistic package scenarios

## Example Test Output

```bash
$ pytest test_sort_function.py -v

test_sort_function.py::TestValidateInputs::test_valid_positive_numbers PASSED
test_sort_function.py::TestValidateInputs::test_zero_values PASSED
test_sort_function.py::TestGetVolume::test_integer_dimensions PASSED
test_sort_function.py::TestPackageSorting::test_standard_small_package PASSED
test_sort_function.py::TestPackageSorting::test_special_bulky_by_volume_not_heavy PASSED
test_sort_function.py::TestPackageSorting::test_rejected_bulky_volume_and_heavy PASSED
...
============================== 28 passed in 0.05s ==============================
```

## Error Handling

The system validates all inputs and raises descriptive exceptions for:
- Zero or negative values
- Invalid data types (strings, None, lists, etc.)
- Empty parameter lists

```python
# This will raise an exception
try:
    sort(0, 10, 10, 10)  # Zero width
except Exception as e:
    print(e)  # "Input parameters must be greater than zero and float or int dtypes"
```