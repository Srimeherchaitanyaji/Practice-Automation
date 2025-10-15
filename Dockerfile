# Use official Python slim image
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements file first for better caching
COPY requirements.txt .

# Install dependencies without cache to keep image small
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your code into the container
COPY . .

# Default command to run tests (can be overridden)
CMD ["pytest", "-v", "Tests/test_practicepage.py", "--html=Reports/report.html"]
