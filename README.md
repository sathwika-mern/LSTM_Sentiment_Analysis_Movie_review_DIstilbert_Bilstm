# IMDB Sentiment Analysis using BiLSTM and DistilBERT

## Project Overview

This project explores deep learning and Transformer-based approaches for sentiment analysis of IMDB movie reviews.

It focuses on classifying movie reviews into two categories:

- Positive
- Negative

The project includes BiLSTM with Attention, an experiment with negation-focused data augmentation, and a fine-tuned DistilBERT model.

## Models and Experiments

### 1. BiLSTM with Attention
- Uses Bidirectional LSTM to process review sequences.
- Attention mechanism helps the model focus on important words.
- Performs binary sentiment classification.

### 2. BiLSTM with Attention and Data Augmentation
- Extends the BiLSTM with Attention experiment.
- Includes negation-focused data augmentation.
- Explores the effect of augmentation on sentiment classification.

### 3. DistilBERT
- Uses the pretrained `distilbert-base-uncased` model.
- Fine-tunes the Transformer for binary sentiment classification.
- Uses Hugging Face Transformers and PyTorch.

## Dataset

**IMDB Movie Reviews Dataset**

- 50,000 labelled movie reviews.
- 25,000 training reviews.
- 25,000 testing reviews.
- Balanced positive and negative sentiment classes.

## Technologies Used

- Python
- PyTorch
- TensorFlow / Keras
- Hugging Face Transformers
- Natural Language Processing (NLP)
- Scikit-learn
- Pandas and NumPy
- Matplotlib and Seaborn
- Streamlit

## Project Structure

```text
IMDB_Sentiment_Analysis_DistilBERT_BiLSTM/
│
├── app1.py
├── best_distilbert_imdb.zip
├── Sentiment_Analysis_BiLSTM_Attention.ipynb
├── Sentiment_Analysis_BiLSTM_Attention_Augmentation.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/sathwika-mern/LSTM_Sentiment_Analysis_Movie_review_DIstilbert_Bilstm.git
```

Navigate to the project directory:

```bash
cd LSTM_Sentiment_Analysis_Movie_review_DIstilbert_Bilstm
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on Linux:

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Run the Streamlit application:

```bash
streamlit run app1.py
```

## Model Evaluation

The DistilBERT experiment achieved **91.08% test accuracy** on the IMDB test dataset.

The BiLSTM experiments are documented in their respective Jupyter notebooks.

## Future Improvements

- Compare different deep learning and Transformer architectures.
- Improve sentiment classification performance.
- Experiment with different sequence lengths and hyperparameters.
- Improve the interactive Streamlit application.

## Acknowledgements

- IMDB Movie Reviews Dataset
- Hugging Face Transformers
- PyTorch and TensorFlow/Keras
