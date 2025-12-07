# Playwright Test Automation

Automated end-to-end testing suite using Playwright and pytest for the Automation Exercise website.

## Features

- ✅ Cart functionality tests (add, delete, checkout)
- ✅ User authentication tests (register, login)
- ✅ Payment processing tests
- ✅ HTML reporting with detailed test steps
- ✅ Parallel test execution with pytest-xdist
- ✅ Screenshot capture on test completion
- ✅ Headed mode for visual debugging

## Prerequisites

- Python 3.8+
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd "Playwright Scripting"
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Playwright browsers:
```bash
playwright install
```

## Project Structure

```
├── tests/
│   ├── test_cart_functionality.py    # Cart tests
│   ├── test_login_functionality.py   # Authentication tests
│   └── __pycache__/
├── screenshots/                      # Test screenshots (auto-generated)
├── reports/                          # HTML reports (auto-generated)
├── pytest.ini                        # pytest configuration
├── requirements.txt                  # Python dependencies
├── .gitignore                        # Git ignore rules
└── README.md                         # This file
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run specific test file
```bash
pytest tests/test_cart_functionality.py -v
```

### Run with HTML reporting
```bash
pytest --html=reports/report.html --self-contained-html
```

### Run in parallel (4 workers)
```bash
pytest -n 4
```

### Run specific test
```bash
pytest tests/test_cart_functionality.py::test_add_to_cart -v
```

## Configuration

Edit `pytest.ini` to customize test behavior:

```ini
[pytest]
testpaths = tests
addopts = --headed -n auto
```

**Options:**
- `--headed` - Show browser window during execution (remove for headless)
- `-n auto` - Run tests in parallel using all CPU cores

To generate HTML reports, use:
```bash
pytest --html=reports/report.html --self-contained-html
```

## Test Cases

### Cart Functionality
- `test_add_to_cart` - Add product to shopping cart
- `test_cart_delete` - Remove product from cart
- `test_checkout` - Complete purchase flow

### Authentication
- `test_register_new_user` - Create new user account
- `test_login_existing_user` - Login with existing credentials

## Viewing Reports

HTML reports are generated when running with the `--html` flag:

```bash
pytest --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in your browser to view results.

## Dependencies

- **playwright** - Browser automation
- **pytest** - Test framework
- **pytest-playwright** - Playwright pytest plugin
- **pytest-xdist** - Parallel execution
- **pytest-html** - HTML reporting

See `requirements.txt` for full list.

## Troubleshooting

### Tests not finding fixtures
```bash
pip install pytest-playwright
playwright install
```

### Screenshot or report folders don't exist
Folders are created automatically on first test run.

### Port already in use error
Change the port in pytest.ini or stop the process using the port.

## CI/CD Integration

To integrate with GitHub Actions, Jenkins, or similar:

```yaml
- name: Run tests
  run: |
    pip install -r requirements.txt
    playwright install
    pytest --html=reports/report.html --self-contained-html
```

## Best Practices

1. **Use unique test data** - Tests use timestamps to generate unique emails
2. **Independent tests** - Each test should not depend on others
3. **Wait for elements** - Use Playwright's built-in waiting mechanisms
4. **Screenshots** - Automatically captured after each test
5. **Parallel execution** - Ensure tests don't share state

## License

[Add your license here]

## Support

For issues or questions, please open an issue in the repository.
