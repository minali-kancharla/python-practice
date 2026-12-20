#!/bin/zsh

# ==========================================
# 1. CREATE MISSING TOPIC DIRECTORIES
# ==========================================

mkdir -p mini-problems/strings
mkdir -p mini-problems/sets
mkdir -p mini-problems/tuples
mkdir -p mini-problems/recursion
mkdir -p mini-problems/generators
mkdir -p mini-problems/modules
mkdir -p mini-problems/exceptions


# ==========================================
# 2. EXPAND EXISTING FUNCTIONS
# ==========================================

touch \
mini-problems/functions/04_default_arguments.py \
mini-problems/functions/05_keyword_arguments.py \
mini-problems/functions/06_return_multiple_values.py \
mini-problems/functions/07_nested_functions.py \
mini-problems/functions/08_lambda_functions.py


# ==========================================
# 3. EXPAND EXISTING LISTS
# ==========================================

touch \
mini-problems/lists/07_nested_lists.py \
mini-problems/lists/08_list_comprehensions.py \
mini-problems/lists/09_sorting_lists.py \
mini-problems/lists/10_copying_lists.py \
mini-problems/lists/11_list_filtering.py


# ==========================================
# 4. EXPAND EXISTING TUPLES
# ==========================================

touch \
mini-problems/tuples/01_create_and_access.py \
mini-problems/tuples/02_tuple_unpacking.py \
mini-problems/tuples/03_tuple_methods.py \
mini-problems/tuples/04_nested_tuples.py \
mini-problems/tuples/05_tuples_as_function_arguments.py


# ==========================================
# 5. EXPAND EXISTING DICTIONARIES
# ==========================================

touch \
mini-problems/dictionaries/16_dictionary_views.py \
mini-problems/dictionaries/17_dictionary_iteration.py \
mini-problems/dictionaries/18_dictionary_filtering.py \
mini-problems/dictionaries/19_lists_of_dictionaries.py


# ==========================================
# 6. EXPAND CLASSES AND INHERITANCE
# ==========================================

touch \
mini-problems/classes_and_inheritance/04_constructors.py \
mini-problems/classes_and_inheritance/05_instance_methods.py \
mini-problems/classes_and_inheritance/06_class_attributes.py \
mini-problems/classes_and_inheritance/07_class_methods.py \
mini-problems/classes_and_inheritance/08_static_methods.py \
mini-problems/classes_and_inheritance/09_dunder_str.py \
mini-problems/classes_and_inheritance/10_dunder_repr.py \
mini-problems/classes_and_inheritance/11_dunder_eq.py \
mini-problems/classes_and_inheritance/12_inheritance.py \
mini-problems/classes_and_inheritance/13_method_overriding.py \
mini-problems/classes_and_inheritance/14_composition.py


# ==========================================
# 7. EXPAND FILE I/O
# ==========================================

touch \
mini-problems/file_io/01_read_entire_file.py \
mini-problems/file_io/02_read_lines.py \
mini-problems/file_io/03_write_file.py \
mini-problems/file_io/04_append_file.py \
mini-problems/file_io/05_count_lines.py \
mini-problems/file_io/06_count_words.py \
mini-problems/file_io/07_process_file_data.py


# ==========================================
# 8. STRINGS
# ==========================================

touch \
mini-problems/strings/01_string_creation.py \
mini-problems/strings/02_string_indexing.py \
mini-problems/strings/03_string_slicing.py \
mini-problems/strings/04_string_methods.py \
mini-problems/strings/05_string_formatting.py \
mini-problems/strings/06_character_count.py \
mini-problems/strings/07_palindrome_checker.py \
mini-problems/strings/08_string_reversal.py \
mini-problems/strings/09_substring_search.py \
mini-problems/strings/10_string_comprehension.py


# ==========================================
# 9. SETS
# ==========================================

touch \
mini-problems/sets/01_create_and_access.py \
mini-problems/sets/02_add_and_remove.py \
mini-problems/sets/03_membership_testing.py \
mini-problems/sets/04_union.py \
mini-problems/sets/05_intersection.py \
mini-problems/sets/06_difference.py \
mini-problems/sets/07_symmetric_difference.py \
mini-problems/sets/08_remove_duplicates.py \
mini-problems/sets/09_set_comprehension.py


# ==========================================
# 10. RECURSION
# ==========================================

touch \
mini-problems/recursion/01_factorial.py \
mini-problems/recursion/02_fibonacci.py \
mini-problems/recursion/03_sum_list.py \
mini-problems/recursion/04_count_occurrences.py \
mini-problems/recursion/05_reverse_string.py \
mini-problems/recursion/06_power_function.py \
mini-problems/recursion/07_binary_search.py \
mini-problems/recursion/08_nested_list_sum.py \
mini-problems/recursion/09_recursive_palindrome.py


# ==========================================
# 11. GENERATORS
# ==========================================

touch \
mini-problems/generators/01_basic_generator.py \
mini-problems/generators/02_countdown.py \
mini-problems/generators/03_multiples_of_four.py \
mini-problems/generators/04_fibonacci_generator.py \
mini-problems/generators/05_next_function.py \
mini-problems/generators/06_generator_expressions.py \
mini-problems/generators/07_generator_pipeline.py


# ==========================================
# 12. MODULES
# ==========================================

touch \
mini-problems/modules/01_importing_modules.py \
mini-problems/modules/02_importing_specific_functions.py \
mini-problems/modules/03_aliases.py \
mini-problems/modules/04_builtin_modules.py \
mini-problems/modules/05_custom_modules.py \
mini-problems/modules/06_module_attributes.py \
mini-problems/modules/07_main_guard.py \
mini-problems/modules/my_module.py


# ==========================================
# 13. EXCEPTIONS
# ==========================================

touch \
mini-problems/exceptions/01_try_except.py \
mini-problems/exceptions/02_multiple_exceptions.py \
mini-problems/exceptions/03_else_finally.py \
mini-problems/exceptions/04_raising_exceptions.py \
mini-problems/exceptions/05_custom_exceptions.py \
mini-problems/exceptions/06_input_validation.py \
mini-problems/exceptions/07_exception_propagation.py


# ==========================================
# 14. ADDITIONAL FUNCTIONALITY
# ==========================================

# Basic unit testing practice
mkdir -p mini-problems/testing

touch \
mini-problems/testing/01_assert_statements.py \
mini-problems/testing/02_unittest_basics.py \
mini-problems/testing/03_test_functions.py


# ==========================================
# 15. CREATE README FILES FOR NEW FOLDERS
# ==========================================

cat > mini-problems/strings/README.md <<'EOF'
# Strings

Exercises covering Python string manipulation and processing.

## Concepts
- String creation and indexing
- Slicing
- String immutability
- String methods
- Formatting
- Character iteration
- Searching and replacing
- String transformations
EOF

cat > mini-problems/sets/README.md <<'EOF'
# Sets

Exercises covering Python sets and set operations.

## Concepts
- Set creation
- Adding and removing elements
- Membership testing
- Union and intersection
- Difference and symmetric difference
- Removing duplicates
- Set comprehensions
EOF

cat > mini-problems/tuples/README.md <<'EOF'
# Tuples

Exercises covering Python tuples and immutable sequences.

## Concepts
- Tuple creation
- Indexing and slicing
- Packing and unpacking
- Tuple methods
- Nested tuples
- Returning multiple values
- Tuples as function arguments
EOF

cat > mini-problems/recursion/README.md <<'EOF'
# Recursion

Exercises exploring recursive problem-solving.

## Concepts
- Recursive function calls
- Base cases
- Recursive cases
- Call stack
- Recursive list processing
- Recursive searching
- Recursion vs iteration
EOF

cat > mini-problems/generators/README.md <<'EOF'
# Generators

Exercises exploring lazy evaluation and generator functions.

## Concepts
- yield
- Generator functions
- next()
- Iteration
- StopIteration
- Generator expressions
- Lazy evaluation
EOF

cat > mini-problems/modules/README.md <<'EOF'
# Modules

Exercises exploring Python modules and code organization.

## Concepts
- import statements
- Importing specific functions
- Aliases
- Built-in modules
- Custom modules
- Module attributes
- __name__
- if __name__ == "__main__"
EOF

cat > mini-problems/exceptions/README.md <<'EOF'
# Exception Handling

Exercises covering error handling and program reliability.

## Concepts
- try and except
- Multiple exception types
- else and finally
- raise
- Custom exceptions
- Input validation
- Exception propagation
EOF

cat > mini-problems/testing/README.md <<'EOF'
# Testing

Exercises introducing Python testing techniques.

## Concepts
- assert statements
- unittest
- Test functions
- Expected vs actual results
- Testing edge cases
- Basic test organization
EOF


# ==========================================
# 16. ADD DOCUMENTATION TO EXISTING FOLDERS
# ==========================================

# Create README only if one does not already exist.

if [ ! -f mini-problems/args_kwargs_scope/README.md ]; then
cat > mini-problems/args_kwargs_scope/README.md <<'EOF'
# Args, Kwargs and Scope

## Concepts
- Positional and keyword arguments
- *args and **kwargs
- Argument unpacking
- Local and global variables
- Variable scope
- The global keyword
EOF
fi

if [ ! -f mini-problems/classes_and_inheritance/README.md ]; then
cat > mini-problems/classes_and_inheritance/README.md <<'EOF'
# Classes and Inheritance

## Concepts
- Classes and objects
- Constructors
- Attributes and methods
- Instance and class attributes
- Dunder methods
- Inheritance
- Method overriding
- Composition
EOF
fi

if [ ! -f mini-problems/dictionaries/README.md ]; then
cat > mini-problems/dictionaries/README.md <<'EOF'
# Dictionaries

## Concepts
- Key-value pairs
- Dictionary methods
- Iteration
- Nested dictionaries
- Dictionary comprehensions
- Unpacking
- Lists of dictionaries
EOF
fi

if [ ! -f mini-problems/functions/README.md ]; then
cat > mini-problems/functions/README.md <<'EOF'
# Functions

## Concepts
- Function definitions
- Parameters and arguments
- Return values
- Default arguments
- Keyword arguments
- Nested functions
- Lambda functions
EOF
fi

if [ ! -f mini-problems/lists/README.md ]; then
cat > mini-problems/lists/README.md <<'EOF'
# Lists

## Concepts
- Indexing and slicing
- List methods
- Nested lists
- List comprehensions
- Sorting
- Copying
- Filtering
EOF
fi

if [ ! -f mini-problems/loops/README.md ]; then
cat > mini-problems/loops/README.md <<'EOF'
# Loops

## Concepts
- for loops
- while loops
- range()
- Nested loops
- Loop control
- Accumulators
EOF
fi

if [ ! -f mini-problems/variables-data-types/README.md ]; then
cat > mini-problems/variables-data-types/README.md <<'EOF'
# Variables and Data Types

## Concepts
- Variables
- Integers and floats
- Strings and booleans
- Type conversion
- Arithmetic
- Input and output
EOF
fi


# ==========================================
# 17. UPDATE MINI-PROBLEMS README
# ==========================================

cat > mini-problems/README.md <<'EOF'
# Mini Problems

Python programming exercises organized by concept.

## Python Fundamentals
- variables-data-types/
- conditionals/
- loops/
- strings/
- functions/

## Data Structures
- lists/
- tuples/
- dictionaries/
- sets/

## Intermediate Python
- args_kwargs_scope/
- classes_and_inheritance/
- recursion/
- generators/
- modules/
- exceptions/
- file_io/

## Applications and Practice
- games/
- testing/

## Running Exercises

From the repository root:

```bash
python3 mini-problems/strings/01_string_creation.py
```

Exercises are organized by topic and numbered where applicable.
EOF


# ==========================================
# 18. FINISHED
# ==========================================

printf "\nRepository expansion completed.\n"
printf "\nNew topic directories:\n"
find mini-problems -type d | sort

printf "\nTotal Python files:\n"
find mini-problems -name "*.py" -type f | wc -l

printf "\nTotal README files:\n"
find . -name "README.md" -type f | wc -l

