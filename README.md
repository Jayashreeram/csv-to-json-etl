# CSV to JSON ETL Pipeline

A simple Python ETL (Extract, Transform, Load) pipeline that converts CSV files to JSON format. This project demonstrates fundamental data engineering concepts and is perfect for learning ETL processes, file handling, and Git/GitHub workflows.

## 🎯 Project Overview

This mini-project implements a basic ETL pipeline that:
- **Extracts** data from CSV files
- **Transforms** the data (cleaning, type conversion, validation)
- **Loads** the processed data into JSON format
- Provides logging and error handling
- Generates processing reports

## 🚀 Features

- ✅ Batch processing of multiple CSV files
- ✅ Data validation and cleaning
- ✅ Comprehensive logging
- ✅ Error handling and recovery
- ✅ Processing summary reports
- ✅ Sample data generation
- ✅ Configurable input/output directories

## 📁 Project Structure

```
csv-to-json-etl/
├── csv_to_json_etl.py    # Main ETL script
├── requirements.txt      # Project dependencies
├── README.md            # Project documentation
├── .gitignore           # Git ignore patterns
├── data/
│   ├── input/           # Input CSV files
│   └── output/          # Output JSON files and reports
└── etl_pipeline.log     # Application logs
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- Git (for version control)

### Local Setup
1. **Clone the repository:**
   ```bash
   git clone https://github.com/YOUR-USERNAME/csv-to-json-etl.git
   cd csv-to-json-etl
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate

   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

### Running the ETL Pipeline

1. **Place your CSV files** in the `data/input/` directory

2. **Run the pipeline:**
   ```bash
   python csv_to_json_etl.py
   ```

3. **Check the results:**
   - Processed JSON files: `data/output/`
   - Processing report: `data/output/etl_report.json`
   - Logs: `etl_pipeline.log`

### Sample Data
The script automatically creates sample data if no CSV files are found in the input directory.

## 📊 Example

### Input CSV (`employees.csv`)
```csv
id,name,age,city,salary
1,John Doe,28,New York,50000
2,Jane Smith,34,Los Angeles,65000
```

### Output JSON (`employees.json`)
```json
{
  "metadata": {
    "total_records": 2,
    "processed_timestamp": "2025-09-08T13:30:00.123456",
    "pipeline_version": "1.0"
  },
  "records": [
    {
      "id": 1,
      "name": "John Doe",
      "age": 28,
      "city": "New York",
      "salary": 50000
    },
    {
      "id": 2,
      "name": "Jane Smith",
      "age": 34,
      "city": "Los Angeles",
      "salary": 65000
    }
  ]
}
```

## 🔧 Configuration

You can customize the ETL pipeline by modifying the `CSVToJSONETL` class initialization:

```python
# Custom input/output directories
etl = CSVToJSONETL(
    input_dir='custom/input/path',
    output_dir='custom/output/path'
)
```

## 🧪 Testing

To test the pipeline with sample data:
```bash
python csv_to_json_etl.py
```

The script will create sample employee data and process it automatically.

## 📈 Learning Objectives

This project helps you learn:
- **ETL Concepts**: Extract, Transform, Load processes
- **Python Programming**: File handling, classes, error handling
- **Data Processing**: CSV/JSON manipulation, data validation
- **Logging**: Application monitoring and debugging
- **Git/GitHub**: Version control and repository management
- **Project Structure**: Best practices for organizing code

## 🔄 GitHub Workflow

### Step-by-Step Git Setup

1. **Initialize local repository:**
   ```bash
   git init
   ```

2. **Add files to staging:**
   ```bash
   git add .
   ```

3. **Create initial commit:**
   ```bash
   git commit -m "Initial commit: CSV to JSON ETL pipeline"
   ```

4. **Create GitHub repository:**
   - Go to [GitHub](https://github.com)
   - Click "New Repository"
   - Name: `csv-to-json-etl`
   - Keep it public for learning purposes

5. **Connect local to remote:**
   ```bash
   git remote add origin https://github.com/YOUR-USERNAME/csv-to-json-etl.git
   ```

6. **Push to GitHub:**
   ```bash
   git branch -M main
   git push -u origin main
   ```

### Regular Workflow
```bash
# Make changes to your code
git add .
git commit -m "Description of changes"
git push origin main
```

## 🛡️ Error Handling

The pipeline includes comprehensive error handling:
- File not found errors
- Invalid CSV format
- Permission errors
- Data validation errors
- JSON serialization errors

All errors are logged with timestamps and detailed messages.

## 🚧 Future Enhancements

Potential improvements for advanced learning:
- [ ] Add support for Excel files
- [ ] Implement data schema validation
- [ ] Add unit tests with pytest
- [ ] Create GitHub Actions for CI/CD
- [ ] Add data quality metrics
- [ ] Implement incremental processing
- [ ] Add database connectivity (PostgreSQL, MongoDB)
- [ ] Create web interface with Flask
- [ ] Add data visualization with pandas/matplotlib

## 📚 Data Engineering Concepts Covered

- **ETL Pipeline Design**: Separation of extract, transform, load phases
- **Data Validation**: Type conversion and cleaning
- **Error Handling**: Graceful failure management
- **Logging**: Monitoring and debugging
- **File Processing**: Batch processing patterns
- **Code Organization**: Class-based design with methods
- **Documentation**: README and code comments
- **Version Control**: Git workflow and GitHub integration

## 🤝 Contributing

This is a learning project! Feel free to:
- Fork the repository
- Create feature branches
- Submit pull requests
- Report issues
- Suggest improvements

## 📄 License

This project is created for educational purposes. Feel free to use and modify for learning.

## 📞 Support

If you encounter issues:
1. Check the logs: `etl_pipeline.log`
2. Verify your Python version: `python --version`
3. Ensure proper file permissions
4. Check the GitHub Issues page

---

**Happy Learning! 🎓**

*Created as part of a data engineering learning journey - January 2026 job placement goal!*
