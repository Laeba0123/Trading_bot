Markdown

# Simplified Binance Futures Trading Bot

A lightweight Python command-line utility built to validate inputs and safely route Market and Limit orders to the Binance Futures Testnet (USDT-M).

## Setup Instructions

1. **Clone the Repository:**
   ```bash
   git clone <your-repo-url>
   cd trading_bot
   Environment Setup:
   Create a virtual environment and install the required dependencies:
   ```

Bash
python -m venv venv

# On Windows:

.\venv\Scripts\activate

# On macOS/Linux:

source venv/bin/activate

pip install -r requirements.txt
Configure API Keys:
Create a .env file in the root directory (use .env.example as a template):

Code snippet
BINANCE_API_KEY="your_futures_testnet_api_key"
BINANCE_SECRET_KEY="your_futures_testnet_secret_key"
How to Run Examples

1. Running Unit Tests
   Execute the test suite across validation layers and order routing structures:

Bash
python -m pytest 2. Executing a Market Order
Bash
python cli.py order --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001 3. Executing a Limit Order
Bash
python cli.py order --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 85000
Architectural Assumptions
Isolated Exceptions: Validation routines throw strict domain errors separated from generic system crashes.

Margin Safeguards: Assumes the target Testnet account has an adequate USDT margin balance prior to command execution.

---

## Step 4: The Critical Clean-Up (Don't leak your keys!)

Before publishing your project to a **public GitHub repository**:

1. Open your `.gitignore` file and ensure it includes lines for `.env`, `venv/`, and `__pycache__/`.
2. Run `git status` in your terminal. **Verify that your real `.env` file containing your production/testnet keys is NOT listed as an untracked file waiting to be committed.**
3. Commit your final changes:
   ```powershell
   git add .
   git commit -m "feat: complete core functional requirements, logs, and unit tests"
   git push origin main
   ```
