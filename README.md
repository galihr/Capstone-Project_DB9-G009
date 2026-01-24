[![Contributors][contributors-shield]][contributors-url]
[![Forks][forks-shield]][forks-url]
[![Stargazers][stars-shield]][stars-url]
[![Issues][issues-shield]][issues-url]
[![MIT License][license-shield]][license-url]

<!-- PROJECT LOGO -->
<br />
<p align="center">
  <a href="https://github.com/galihr/Capstone-Project_DB9-G009">
    <img src="https://github.com/galihr/Capstone-Project_DB9-G009/blob/master/Dashboard/logo.png" width='250dp' alt="Logo">
  </a>

  <h3 align="center">PantauPangan</h3>

  <p align="center">
    An application designed to predict food commodity price using machine learning 
    <br />
    <a href="https://github.com/galihr/Capstone-Project_DB9-G009"><strong>Explore the docs »</strong></a>
    <br />
    <br />
    <a href="https://github.com/galihr/Capstone-Project_DB9-G009">View Guidelines</a>
    ·
    <a href="https://github.com/galihr/Capstone-Project_DB9-G009/issues">Report Bug</a>
    ·
    <a href="https://github.com/galihr/Capstone-Project_DB9-G009/issues">Request Feature</a>
  </p>
</p>


<!-- TABLE OF CONTENTS -->
<details open="open">
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#features">Features</a></li>
        <li><a href="#tech-stack">Tech Stack</a></li>
      </ul>
    </li>
    <li><a href="#step-by-step-guide">Step-by-Step Guide</a></li>
    <li><a href="#suggestion">Suggestion</a></li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
  </ol>
</details>


<!-- ABOUT THE PROJECT -->
## About The Project

PantauPangan is a machine learning–based system designed to monitor, analyze, and predict food commodity price trends in Indonesia. This system utilizes historical price data and predictive models to support better decision-making in food price monitoring and management.

## Features
- Machine Learning food commodity price using Random Forest Regression.
- Dashboard for food commodity price data visualization.


## Tech Stack
- **Programming Language**: Python
- **Data Science & Analysis**: Pandas, NumPy
- **Machine Learning**: Scikit-learn (Random Forest Regression)
- **Dashboard & User Interface**: Streamlit
- **Evaluation Metrics**: MAE, MSE


## Step-by-Step Guide

### 1. Dataset Preparation
1. **Gather Data**:
   - Collect food commodity price data from official sources (Badan Pangan Nasional)
      Link:https://data.badanpangan.go.id/datasetpublications/178/rata-rata-harga-pangan-bulanan-konsumen-provinsi
      Link:https://data.badanpangan.go.id/datasetpublications/jae/rata-rata-harga-pangan-bulanan-produsen-provinsi 
      (historical monthly food commodity prices for consumers and producers by province).
   - Data includes:
     - Date
     - Commodity name
     - Average price
     - Region information
   - Organize the data into structured folder

2. **Data Cleaning and Validation**:
   - Remove duplicate records and handle missing values.
   - Filter data based on a specified time range.
   - Ensure price values fall within a reasonable and valid range.

3. **Preprocess Data**:
   - Encode categorical variables (commodities and regions) using Label Encoding.
   - Extract time-based features such as month and year from date fields.
   - Apply normalization or standardization if required by the machine learning model.
   - split dataset into training and testing sets for model development.


### 2. Machine Learning Model Development
1. **Setup Environment**:
   - Using the Python programming language.
   - Main libraries:
     - Pandas
     - NumPy
     - Matplotlib
     - Seaborn
     - Scikit-learn
  - The dataset used is the result of preprocessing and data cleaning, stored in the        file: data_cleaned.csv

2. **Machine Learning Modelling**:
   - Apply several regression models for comparison:
     - Gradient boosting
     - Support Vector Regression (SVR)
     - Random Forest Regression
     - Split the dataset into training and test data using train_test_split.

3. **Train Model**:
   - The baseline model was trained using training data to obtain initial performance.
   - Hyperparameter adjustments (tuning) were then performed to improve model         performance, particularly for Random Forest Regression.
   - The tuning process was performed separately to ensure performance improvements compared to the baseline.

4. **Evaluate and Save Model**:
   - Each model was evaluated using test data.
   - Evaluation metrics used:
     - Mean Absolute Error (MAE)
     - Mean Squared Error (MSE)
     - Based on the evaluation results, Random Forest Regression produced the lowest   error and was selected as the final model.
       
5. **Final Prediction**:
   - The final prediction process and results are saved in the notebook: 04_Final_Model_Prediction.ipynb
   - The prediction results are saved in the file:
     - hasil_prediksi_final.csv
     - data_with_prediction.csv

### 3. Dashboard Development (Streamlit)
1. **Setup Dashboard**:
   - Build an interactive dashboard using Streamlit.
   - The dashboard can be accessed through a web browser as a user interface.

2. **Data Visualization**:
   - Displays commodity price trends over time.
   - Provides a graph of average monthly prices.
   - Displays price comparisons between periods.

3. **User Interaction**:
   - Provides interactive features:
     - Commodity selection using selectboxes
     - Time range selection using date_input
     - Prediction parameter settings using sliders
  - Visualizations and prediction results are dynamically updated based on user input.

### 4. Model Prediction & Evaluation Display
1. **Price Prediction**:
   - Using a selected Random Forest Regression model to predict commodity prices.
   - Displaying the predicted price results on the dashboard.


### 5. Deployment
1. **Dashboard Deploymetn**:
   - Run the Streamlit application as a web-based prototype.
   - The application can be run locally or hosted on a cloud platform.

2. **User Access**:
   - Users can access the dashboard through a browser.
   - The dashboard serves as a Minimum Viable Product (MVP) for analyzing and predicting food commodity prices.


## Suggestion
- External Data Integration (Weather (BMKG), Harvest season, National holidays).
- Early Warning System (Conceptual)
- Prediction Range


## Usage
1. Download the APK from [here](https://drive.google.com/file/d/14xWhQk_C0Zi_e7KRtWUQkMjRsBNxaVw9/view?usp=drive_link).
2. Install the app on your Android device.
3. Follow the app instructions to capture or upload waste images and manage waste data efficiently.


## License

Distributed under the MIT License. See `LICENSE` for more information.


## Contact

<li><a href='https://www.linkedin.com/in/tonmard/'>Tony Mardyansyah</a></li>
<li><a href='https://www.linkedin.com/in/adhiya-pratama-p-e-7112b0122/'>Adhiya Pratama Putra Effendi</a></li>
<li><a href='https://www.linkedin.com/in/galih-rashif-husaini/'>Galih Rashif Husaini</a></li>
<li><a href='http://linkedin.com/in/iqlima-rahmawati'>Iqlima Rahmawati</a>

<!-- MARKDOWN LINKS & IMAGES -->
<!-- https://www.markdownguide.org/basic-syntax/#reference-style-links -->
[contributors-shield]: 
[contributors-url]: 
[forks-shield]: 
[forks-url]: 
[stars-shield]: 
[stars-url]:
[issues-shield]: 
[issues-url]: 
[license-shield]: 
[license-url]: 
