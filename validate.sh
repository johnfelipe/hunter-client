#!/bin/bash

# Script to validate code quality

echo "Hunter.io API Client - Code Quality Validation"
echo "=============================================="
echo

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Function to run command and check result
run_check() {
    local name=$1
    local command=$2
    
    echo -n "Running $name... "
    
    if eval $command > /dev/null 2>&1; then
        echo -e "${GREEN}✓ PASSED${NC}"
        return 0
    else
        echo -e "${RED}✗ FAILED${NC}"
        echo "  Command: $command"
        eval $command
        return 1
    fi
}

# Track overall status
all_passed=true

# Run all checks
run_check "MyPy (src)" "python -m mypy src/hunter_client --config-file=setup.cfg" || all_passed=false
run_check "MyPy (tests)" "python -m mypy tests/ --config-file=setup.cfg" || all_passed=false
run_check "Flake8 (src)" "python -m flake8 src/hunter_client --config=setup.cfg" || all_passed=false
run_check "Flake8 (tests)" "python -m flake8 tests --config=setup.cfg" || all_passed=false
run_check "Flake8 (example)" "python -m flake8 example.py --config=setup.cfg" || all_passed=false
run_check "Pytest" "python -m pytest tests/" || all_passed=false

echo
echo "=============================================="

if $all_passed; then
    echo -e "${GREEN}All checks passed!${NC}"
    exit 0
else
    echo -e "${RED}Some checks failed. Please fix the issues above.${NC}"
    exit 1
fi
