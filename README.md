# El País Cross-Browser Automation Framework

## Overview
This project is a cloud-enabled Selenium automation framework that validates the **El País (Spanish news) Opinion section** across multiple browsers and real mobile devices using BrowserStack.

Along with validation, the system extracts article data, translates it to English, performs text analysis, and generates a structured dataset.  
The goal is to simulate how QA Automation Engineers verify web applications in real production-like environments.

---

## Key Objectives
- Verify that the Opinion section loads correctly across platforms
- Demonstrate Selenium Remote WebDriver usage
- Execute parallel cloud tests
- Process real web content
- Generate automated reports

---

## Features
- Automated website navigation using Selenium 4
- Extraction of the first 5 Opinion articles
- Title and description scraping
- Cover image download
- Spanish → English translation
- Keyword frequency analysis using NLP
- Excel dataset generation
- Parallel execution
- Cross-browser testing on real devices via BrowserStack

---

## Tech Stack
| Technology | Purpose |
|-----------|------|
| Python | Core programming language |
| Selenium 4 | Browser automation |
| BrowserStack | Cloud cross-browser testing |
| BeautifulSoup | HTML parsing |
| Requests | Image download |
| Deep-Translator | Translation API |
| NLTK | Text processing |
| Pandas | Dataset creation |

---

## Architecture

### Local Execution
Local Machine → Selenium WebDriver → Chrome → Data Extraction → Translation → Analysis → Excel Report

### Cloud Execution
Local Machine → Selenium RemoteWebDriver → BrowserStack Cloud Grid →  
Windows / macOS / Android / iOS Devices (Parallel)

---

## Cross-Browser Environments Tested
- Windows 11 – Chrome
- Windows 10 – Firefox
- macOS – Safari
- Samsung Galaxy (Android)
- iPhone (iOS)

All sessions are recorded and viewable in the BrowserStack Automate dashboard.

---

## Workflow
1. Open El País Opinion page
2. Collect the first five article links
3. Visit each article
4. Extract title and description
5. Download cover image
6. Translate Spanish content to English
7. Perform keyword analysis
8. Generate dataset
9. Validate across 5 cloud environments in parallel

---

## Installation

### 1. Clone the repository

git clone https://github.com/anonymousproxi/EL-Paise-Webscraping-Automation

cd ElPais-CrossBrowser-Automation


### 2. Install dependencies

pip install selenium beautifulsoup4 requests deep-translator nltk pandas openpyxl


### 3. Download NLP data

python -m nltk.downloader punkt
python -m nltk.downloader stopwords


---

## Run the Project

### Local Execution

python main.py


### BrowserStack Parallel Execution
Add your BrowserStack `username` and `access_key` inside `browserstack_config.py`, then run:


python browserstack_parallel_test.py


---

## Output
The project generates:
- Downloaded article images
- Translated article dataset (Excel)
- NLP keyword analysis
- BrowserStack session recordings

---

## Screenshots
<img width="1606" height="1032" alt="Image" src="https://github.com/user-attachments/assets/e3cf6150-2c24-40e4-b09b-8ff56894526f" />
<img width="1919" height="1031" alt="Image" src="https://github.com/user-attachments/assets/4d9530ed-8027-487e-8aad-1afaf4ec872a" />
<img width="1919" height="969" alt="Image" src="https://github.com/user-attachments/assets/983da850-cddc-46ae-b1b4-39ec9d4d949c" />
<img width="1919" height="967" alt="Image" src="https://github.com/user-attachments/assets/f7bc8422-a855-4da9-b1b3-957f2a31a1fd" />

---

## Learning Outcomes
This project demonstrates:
- Selenium W3C WebDriver usage
- Remote execution on cloud grid
- Parallel test execution
- Handling dynamic websites
- Cross-platform compatibility testing
- Automation reporting workflow

---

## Author
**Kaushik Pal**  
Final Year Computer Engineering (AI/ML) Student  
Interested in QA Automation Engineering, Backend Development, and DevOps

---

## Disclaimer
This project is created for educational and demonstration purposes only.  
No data is stored or redistributed commercially.
