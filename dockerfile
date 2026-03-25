# Use a Python image that includes Debian (better for OpenCV dependencies)
FROM python:3.9-slim

# Set the working directory
WORKDIR /app

# Install system dependencies for OpenCV and GUI rendering
RUN apt-get update && apt-get install -y \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender1 \
    && rm -rf /var/lib/apt/lists/*

# Copy your requirements and script
# (Assuming you put opencv-python, numpy, and kociemba in requirements.txt)
RUN pip install --no-cache-dir opencv-python numpy kociemba

COPY rubik_sol.py .

# Run the script
CMD ["python", "rubik_sol.py"]