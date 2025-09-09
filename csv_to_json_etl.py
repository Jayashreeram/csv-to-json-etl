
"""
CSV to JSON ETL Pipeline
A simple Extract, Transform, Load script that converts CSV files to JSON format
Created as a mini-project for data engineering learning
"""

import csv
import json
import os
import sys
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('etl_pipeline.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

class CSVToJSONETL:
    """
    A simple ETL class to convert CSV files to JSON format
    """

    def __init__(self, input_dir='data/input', output_dir='data/output'):
        """
        Initialize the ETL pipeline

        Args:
            input_dir (str): Directory containing input CSV files
            output_dir (str): Directory for output JSON files
        """
        self.input_dir = input_dir
        self.output_dir = output_dir
        self.processed_files = []

        # Ensure directories exist
        os.makedirs(input_dir, exist_ok=True)
        os.makedirs(output_dir, exist_ok=True)

    def extract(self, csv_file_path):
        """
        Extract data from CSV file

        Args:
            csv_file_path (str): Path to the CSV file

        Returns:
            list: List of dictionaries representing CSV rows
        """
        try:
            logging.info(f"Extracting data from {csv_file_path}")

            data = []
            with open(csv_file_path, 'r', encoding='utf-8', newline='') as csv_file:
                csv_reader = csv.DictReader(csv_file)
                data = list(csv_reader)

            logging.info(f"Successfully extracted {len(data)} records")
            return data

        except FileNotFoundError:
            logging.error(f"File not found: {csv_file_path}")
            return []
        except Exception as e:
            logging.error(f"Error extracting data from {csv_file_path}: {str(e)}")
            return []

    def transform(self, data):
        """
        Transform the extracted data

        Args:
            data (list): List of dictionaries from CSV

        Returns:
            dict: Transformed data with metadata
        """
        try:
            logging.info("Transforming data...")

            # Basic transformations
            transformed_data = {
                "metadata": {
                    "total_records": len(data),
                    "processed_timestamp": datetime.now().isoformat(),
                    "pipeline_version": "1.0"
                },
                "records": []
            }

            for record in data:
                # Clean and transform each record
                clean_record = {}
                for key, value in record.items():
                    # Remove leading/trailing whitespace and handle empty values
                    clean_key = key.strip() if key else "unknown_field"
                    clean_value = value.strip() if value else None

                    # Convert numeric strings to numbers if possible
                    if clean_value and clean_value.replace('.', '').replace('-', '').isdigit():
                        try:
                            clean_value = int(clean_value) if '.' not in clean_value else float(clean_value)
                        except ValueError:
                            pass  # Keep as string if conversion fails

                    clean_record[clean_key] = clean_value

                transformed_data["records"].append(clean_record)

            logging.info(f"Successfully transformed {len(data)} records")
            return transformed_data

        except Exception as e:
            logging.error(f"Error transforming data: {str(e)}")
            return {"metadata": {"error": str(e)}, "records": []}

    def load(self, data, output_file_path):
        """
        Load transformed data to JSON file

        Args:
            data (dict): Transformed data
            output_file_path (str): Path for output JSON file

        Returns:
            bool: Success status
        """
        try:
            logging.info(f"Loading data to {output_file_path}")

            with open(output_file_path, 'w', encoding='utf-8') as json_file:
                json.dump(data, json_file, indent=2, ensure_ascii=False)

            logging.info(f"Successfully loaded data to {output_file_path}")
            return True

        except Exception as e:
            logging.error(f"Error loading data to {output_file_path}: {str(e)}")
            return False

    def process_file(self, csv_filename):
        """
        Process a single CSV file through the ETL pipeline

        Args:
            csv_filename (str): Name of the CSV file to process

        Returns:
            bool: Success status
        """
        input_path = os.path.join(self.input_dir, csv_filename)
        output_filename = csv_filename.rsplit('.', 1)[0] + '.json'
        output_path = os.path.join(self.output_dir, output_filename)

        # ETL Process
        extracted_data = self.extract(input_path)
        if not extracted_data:
            return False

        transformed_data = self.transform(extracted_data)
        success = self.load(transformed_data, output_path)

        if success:
            self.processed_files.append({
                'input_file': csv_filename,
                'output_file': output_filename,
                'records_processed': len(extracted_data),
                'timestamp': datetime.now().isoformat()
            })

        return success

    def run_pipeline(self):
        """
        Run the ETL pipeline for all CSV files in the input directory
        """
        logging.info("Starting ETL pipeline...")

        csv_files = [f for f in os.listdir(self.input_dir) if f.lower().endswith('.csv')]

        if not csv_files:
            logging.warning(f"No CSV files found in {self.input_dir}")
            return

        successful = 0
        failed = 0

        for csv_file in csv_files:
            logging.info(f"Processing {csv_file}...")
            if self.process_file(csv_file):
                successful += 1
            else:
                failed += 1

        # Summary report
        logging.info(f"ETL Pipeline completed!")
        logging.info(f"Files processed successfully: {successful}")
        logging.info(f"Files failed: {failed}")

        # Generate summary report
        self.generate_report()

    def generate_report(self):
        """
        Generate a summary report of the ETL process
        """
        report = {
            "pipeline_summary": {
                "run_timestamp": datetime.now().isoformat(),
                "total_files_processed": len(self.processed_files),
                "input_directory": self.input_dir,
                "output_directory": self.output_dir
            },
            "processed_files": self.processed_files
        }

        report_path = os.path.join(self.output_dir, 'etl_report.json')
        with open(report_path, 'w', encoding='utf-8') as report_file:
            json.dump(report, report_file, indent=2, ensure_ascii=False)

        logging.info(f"Summary report generated: {report_path}")


def create_sample_data():
    """
    Create sample CSV data for demonstration
    """
    sample_data = [
        ["id", "name", "age", "city", "salary"],
        ["1", "John Doe", "28", "New York", "50000"],
        ["2", "Jane Smith", "34", "Los Angeles", "65000"],
        ["3", "Mike Johnson", "29", "Chicago", "55000"],
        ["4", "Sarah Wilson", "31", "Houston", "60000"],
        ["5", "David Brown", "26", "Phoenix", "48000"]
    ]

    os.makedirs('data/input', exist_ok=True)
    with open('data/input/employees.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(sample_data)

    print("Sample data created: data/input/employees.csv")


if __name__ == "__main__":
    # Create sample data if input directory is empty
    if not os.path.exists('data/input') or not os.listdir('data/input'):
        create_sample_data()

    # Initialize and run the ETL pipeline
    etl = CSVToJSONETL()
    etl.run_pipeline()
