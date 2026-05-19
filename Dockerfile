

# Base Image
FROM python:3.10

# Set Working Directory
WORKDIR /app

# Copy Project Files
COPY . /app

# Install Required Libraries
RUN pip install pandas
RUN pip install numpy
RUN pip install matplotlib
RUN pip install seaborn
RUN pip install scikit-learn
RUN pip install plotly
RUN pip install azure-ai-ml
RUN pip install azure-identity

# Expose Port
EXPOSE 8050

# Run Dashboard Script
CMD ["python", "project_files/dashboard.py"]

