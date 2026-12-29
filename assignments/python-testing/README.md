# 📘 Assignment: Testing Python Applications

## 🎯 Objective

Use `pytest` to write reliable unit tests for an existing Python gradebook module. Practice checking normal behavior, error cases, and boundary values without changing the program being tested.

## 📝 Tasks

### 🛠️ Set Up Pytest and Test Gradebook Functions

#### Description

Install `pytest`, review the provided `gradebook.py` module, and create a test file named `test_gradebook.py`. Write tests for adding a score and calculating an average.

#### Requirements

Completed test file should:

- Import `add_score` and `average_score` from `gradebook`
- Verify that `add_score([80, 90], 75)` returns `[80, 90, 75]`
- Verify that `add_score` does not change the original list
- Verify that `average_score([80, 90, 70])` returns `80`
- Run with `python -m pytest -q`

### 🛠️ Test Errors and Boundary Values

#### Description

Add tests for invalid scores and an empty gradebook. Use `pytest.raises` to check that the module reports invalid input with `ValueError`.

#### Requirements

Completed test file should:

- Verify that adding a score below `0` or above `100` raises `ValueError`
- Verify that calculating the average of an empty list raises `ValueError`
- Verify that asking for a letter grade below `0` or above `100` raises `ValueError`
- Keep the tests independent so one test's data does not affect another

### 🛠️ Parameterize Letter Grade Tests

#### Description

Use `pytest.mark.parametrize` to check the letter-grade cutoffs, including values right at and just below each cutoff.

#### Requirements

Completed test file should:

- Check the expected letter grade for scores `0`, `59`, `60`, `69`, `70`, `79`, `80`, `89`, `90`, and `100`
- Use one parameterized test for these score-and-grade pairs
- Pass all tests when run with `python -m pytest -q`
