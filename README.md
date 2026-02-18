# AIE314 Tutorial 1: Preprocessing Unstructured Data for LLM Applications

## Team Members
- mohamed mahfouz mohamed (ID: 22101374)
- seif elden ahmed ebrahem (ID: 22101321)
- Mahmoud mohamed kamel (ID: 22101160)
- mohamed khames saad (ID: 22101250)
- fares hassan (ID: 22101096)

## Project Description
This project involves preprocessing unstructured data from various document types (PDF, CSV, Word, PowerPoint, EPUB) and converting them into a normalized JSON format. This is a crucial step for preparing data for Large Language Model (LLM) applications, such as RAG (Retrieval-Augmented Generation) bots.

## Directory Structure
- `output/`: Contains the normalized JSON files for each processed document.
- `preprocessing.ipynb`: The Jupyter notebook containing the preprocessing pipeline.
- `README.md`: Project documentation.

## How to Run the Code
1.  Ensure you have Python installed.
2.  Install the necessary libraries:
    ```bash
    pip install pandas PyPDF2 python-docx python-pptx EbookLib beautifulsoup4
    ```
3.  Run the preprocessing script:
    ```bash
    python preprocessing.py
    ```
    Or open the `preprocessing.ipynb` notebook and run all cells.
4.  Check the `output/` folder for the generated JSON files.
