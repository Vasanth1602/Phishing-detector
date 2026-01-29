# Step 1: Use an official Python runtime as a parent image
FROM python:3.10-slim

# Step 2: Set the working directory in the container to /app
WORKDIR /app

# Step 3: Copy the current directory contents into the container
COPY . /app

# Step 4: Install dependencies from the requirements.txt file
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Expose the port Streamlit will run on
EXPOSE 8501

# Step 6: Command to run the application using Streamlit
CMD ["streamlit", "run", "URL_Detection.py"]
