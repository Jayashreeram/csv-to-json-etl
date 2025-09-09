# Step-by-Step GitHub Setup Guide

## 📋 Complete Setup Instructions for CSV to JSON ETL Project

### Phase 1: Local Development Setup

#### 1.1 Create Project Directory
```bash
# Create and navigate to project directory
mkdir csv-to-json-etl
cd csv-to-json-etl
```

#### 1.2 Initialize Git Repository
```bash
# Initialize git repository
git init

# Configure git (replace with your details)
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

#### 1.3 Create Project Files
Create all the project files (I'll provide them separately):
- `csv_to_json_etl.py` (main ETL script)
- `requirements.txt` (dependencies)
- `README.md` (documentation)
- `.gitignore` (files to ignore)
- `test_etl.py` (test script)
- `.github/workflows/etl-pipeline.yml` (GitHub Actions)

#### 1.4 Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install any additional dependencies if needed
pip install -r requirements.txt
```

#### 1.5 Test the Project Locally
```bash
# Test the ETL pipeline
python test_etl.py

# Run the main ETL script
python csv_to_json_etl.py
```

### Phase 2: GitHub Repository Setup

#### 2.1 Create GitHub Repository
1. Go to [GitHub.com](https://github.com)
2. Click the **"+"** icon in the top-right corner
3. Select **"New repository"**
4. Fill in repository details:
   - **Repository name:** `csv-to-json-etl`
   - **Description:** `Python ETL pipeline for converting CSV files to JSON format`
   - **Visibility:** Public (for learning/portfolio purposes)
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click **"Create repository"**

#### 2.2 Connect Local Repository to GitHub
```bash
# Add GitHub repository as remote origin
git remote add origin https://github.com/YOUR-USERNAME/csv-to-json-etl.git

# Verify the remote was added
git remote -v
```

#### 2.3 Stage and Commit Files
```bash
# Add all files to staging area
git add .

# Check what files are staged
git status

# Create initial commit
git commit -m "Initial commit: CSV to JSON ETL pipeline with GitHub Actions"
```

#### 2.4 Push to GitHub
```bash
# Set the default branch name (if not already set)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Phase 3: Verification and Testing

#### 3.1 Verify Repository on GitHub
1. Go to your repository URL: `https://github.com/YOUR-USERNAME/csv-to-json-etl`
2. Verify all files are present:
   - ✅ `README.md` displays properly
   - ✅ `.github/workflows/etl-pipeline.yml` is in correct location
   - ✅ All Python files are present
   - ✅ `.gitignore` is working (no unnecessary files committed)

#### 3.2 Check GitHub Actions
1. Go to the **"Actions"** tab in your repository
2. You should see the ETL Pipeline Test workflow
3. The workflow should run automatically on push
4. Check if it passes (green checkmark) or fails (red X)

#### 3.3 Test the Pipeline Locally Again
```bash
# Final local test
python csv_to_json_etl.py

# Check the output
ls data/output/
cat data/output/etl_report.json
```

### Phase 4: Regular Development Workflow

#### 4.1 Making Changes
```bash
# Make changes to your code
# Edit files using your preferred editor

# Check what changed
git status
git diff

# Stage changes
git add .

# Commit with descriptive message
git commit -m "Add feature: enhanced data validation"

# Push to GitHub
git push origin main
```

#### 4.2 Creating Feature Branches (Advanced)
```bash
# Create and switch to feature branch
git checkout -b feature/add-excel-support

# Make changes and commit
git add .
git commit -m "Add Excel file support"

# Push feature branch
git push origin feature/add-excel-support

# Create Pull Request on GitHub
# Then merge back to main
```

### Phase 5: Project Enhancement Ideas

#### 5.1 Immediate Enhancements
- [ ] Add more sample CSV files
- [ ] Implement error recovery mechanisms
- [ ] Add data validation rules
- [ ] Create configuration file for settings

#### 5.2 Advanced Features
- [ ] Add database connectivity (PostgreSQL/MongoDB)
- [ ] Implement incremental data processing
- [ ] Add web interface with Flask
- [ ] Create data quality reports
- [ ] Add email notifications for pipeline completion

#### 5.3 DevOps Enhancements
- [ ] Add Docker containerization
- [ ] Implement proper CI/CD pipeline
- [ ] Add automated testing with pytest
- [ ] Set up monitoring and alerting
- [ ] Deploy to cloud (AWS/GCP/Azure)

### 🛠️ Troubleshooting Common Issues

#### Issue: Git push fails with authentication error
**Solution:**
```bash
# Use personal access token instead of password
# Or set up SSH keys for GitHub
```

#### Issue: GitHub Actions workflow fails
**Solution:**
1. Check the Actions tab for error details
2. Verify file paths in workflow YAML
3. Check Python syntax errors
4. Ensure all required files are committed

#### Issue: ETL script doesn't find input files
**Solution:**
```bash
# Create the required directory structure
mkdir -p data/input
mkdir -p data/output

# Add sample CSV files to data/input/
```

#### Issue: Permission denied errors
**Solution:**
```bash
# Fix file permissions (Linux/macOS)
chmod +x csv_to_json_etl.py

# Or run with python explicitly
python csv_to_json_etl.py
```

### 📚 Learning Resources

#### Git/GitHub
- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)

#### Python ETL
- [Python ETL Best Practices](https://docs.python.org/3/tutorial/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Data Engineering with Python](https://www.dataengineering.org/)

#### Data Engineering
- [Apache Airflow](https://airflow.apache.org/)
- [Great Expectations](https://greatexpectations.io/)
- [dbt (data build tool)](https://www.getdbt.com/)

### 🎯 Success Metrics

After completing this project, you should be able to:
- ✅ Create and manage a Git repository
- ✅ Push code to GitHub
- ✅ Set up GitHub Actions for CI/CD
- ✅ Write Python ETL scripts
- ✅ Handle file operations and error management
- ✅ Create comprehensive documentation
- ✅ Follow best practices for project structure

### 🎉 Next Steps

1. **Complete this project** following all steps
2. **Add it to your portfolio** - great for job interviews!
3. **Enhance the features** based on learning objectives
4. **Share your progress** on LinkedIn/social media
5. **Start your next data engineering project**

---

**Remember: This project demonstrates practical data engineering skills that employers look for!**

*Good luck with your January 2026 job placement goal! 🚀*
