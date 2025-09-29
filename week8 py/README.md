📖 CORD-19 Research Data Explorer

This project is part of a data analysis assignment on the CORD-19 research dataset.
It explores COVID-19 research publications and builds an interactive Streamlit web application to display insights.

📂 Project Structure
Frameworks_Assignment/ │ ├── analysis.ipynb # Jupyter Notebook for exploration & analysis ├── analysis.py # Python script version of the analysis ├── app.py # Streamlit interactive app ├── requirements.txt # Python dependencies ├── metadata.csv # Dataset file (not uploaded here due to size) └── README.md # Project documentation

⚙️ Installation & Setup
1. Clone the Repository
git clone https://github.com/<your-username>/Frameworks_Assignment.git
cd Frameworks_Assignment

2. Create a Virtual Environment (Recommended)

python -m venv venv
venv\Scripts\activate      # Windows

3. Install Dependencies
pip install -r requirements.txt

📊 Dataset
The dataset is from the CORD-19 Research Challenge on Kaggle.
it is 1GB so i can't upload it to github

Only the metadata.csv file is required for this assignment.

Place the file in the project root folder.

🚀 Usage
Run Analysis (Notebook or Script)
Open and run analysis.ipynb in Jupyter Notebook
or

Run the script:

bash
python analysis.py
Run the Streamlit App

bash
streamlit run app.py
Then open the local server link shown in the terminal (usually http://localhost:8501).

📈 Features
✔ Publications by year (trend of research activity)
✔ Top journals publishing COVID-19 papers
✔ Word frequency in paper titles (word cloud)
✔ Top data sources
✔ Interactive year filtering with Streamlit

📷 Example 

📅 Publications by Year

📚 Top Journals Bar Chart

☁ Word Cloud of Titles

🌐 Source Distribution

📝 Reflection
Challenges
Cleaning missing data in metadata.csv

Converting publication dates into usable format

Handling large dataset size during analysis

Learnings
Practiced data cleaning and preparation with pandas

Built visualizations using matplotlib & seaborn

Gained hands-on experience with Streamlit apps

Learned the basics of the data science workflow

👨‍💻 Author
Dorcas Gakunga
