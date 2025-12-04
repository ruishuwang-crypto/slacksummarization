#!/bin/bash
# Verification script to check if the agent is properly set up

echo "Slack Summarization Agent - Setup Verification"
echo "==============================================="
echo ""

ERRORS=0

# Check Python version
echo "[1/7] Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
    echo "  ✓ Python 3 found: $PYTHON_VERSION"
else
    echo "  ✗ Python 3 not found"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check for required files
echo "[2/7] Checking required files..."
FILES=("agent.py" "config.py" "slack_client.py" "summarizer.py" "requirements.txt" ".env.example")
for file in "${FILES[@]}"; do
    if [ -f "$file" ]; then
        echo "  ✓ $file exists"
    else
        echo "  ✗ $file missing"
        ERRORS=$((ERRORS + 1))
    fi
done
echo ""

# Check Python syntax
echo "[3/7] Validating Python syntax..."
PY_FILES=("agent.py" "config.py" "slack_client.py" "summarizer.py" "validate_config.py" "test_summarizer.py")
for file in "${PY_FILES[@]}"; do
    if python3 -m py_compile "$file" 2>/dev/null; then
        echo "  ✓ $file syntax OK"
    else
        echo "  ✗ $file has syntax errors"
        ERRORS=$((ERRORS + 1))
    fi
done
echo ""

# Check if .env exists
echo "[4/7] Checking configuration..."
if [ -f ".env" ]; then
    echo "  ✓ .env file exists"
    python3 validate_config.py &> /dev/null
    if [ $? -eq 0 ]; then
        echo "  ✓ Configuration is valid"
    else
        echo "  ⚠ Configuration may need attention (run: python3 validate_config.py)"
    fi
else
    echo "  ⚠ .env file not found (copy from .env.example)"
fi
echo ""

# Test summarizer logic
echo "[5/7] Testing summarization logic..."
if python3 test_summarizer.py &> /dev/null; then
    echo "  ✓ Summarizer tests passed"
else
    echo "  ✗ Summarizer tests failed"
    ERRORS=$((ERRORS + 1))
fi
echo ""

# Check documentation
echo "[6/7] Checking documentation..."
DOC_FILES=("README.md" "QUICKSTART.md" "PROJECT_STRUCTURE.md")
for file in "${DOC_FILES[@]}"; do
    if [ -f "$file" ] && [ -s "$file" ]; then
        echo "  ✓ $file exists and not empty"
    else
        echo "  ✗ $file missing or empty"
        ERRORS=$((ERRORS + 1))
    fi
done
echo ""

# Check scripts are executable
echo "[7/7] Checking script permissions..."
SCRIPTS=("run.sh" "validate_config.py" "test_summarizer.py")
for script in "${SCRIPTS[@]}"; do
    if [ -x "$script" ]; then
        echo "  ✓ $script is executable"
    else
        echo "  ⚠ $script is not executable (run: chmod +x $script)"
    fi
done
echo ""

# Summary
echo "==============================================="
if [ $ERRORS -eq 0 ]; then
    echo "✓ Setup verification complete - No errors found!"
    echo ""
    echo "Next steps:"
    echo "  1. Create .env from .env.example: cp .env.example .env"
    echo "  2. Add your Slack Bot Token to .env"
    echo "  3. Run: python3 agent.py"
    echo ""
    exit 0
else
    echo "✗ Setup verification found $ERRORS error(s)"
    echo "Please fix the errors above and try again."
    echo ""
    exit 1
fi
