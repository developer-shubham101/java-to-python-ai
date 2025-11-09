# Lesson 12: Deep Learning Advanced - CNNs, RNNs & Transfer Learning
# RNN for IMDB Sentiment Analysis

# This script demonstrates how to build a simple Recurrent Neural Network (RNN)
# for sentiment analysis on the IMDB movie review dataset.
#
# To run this script:
# python -m lesson-12-advanced-dl.rnn_sentiment_analysis

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, SimpleRNN, Dense
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences

def build_rnn_model(num_words, embedding_dim, max_len):
    """
    Builds a simple RNN model for sentiment analysis.
    """
    model = Sequential([
        Embedding(input_dim=num_words, output_dim=embedding_dim, input_length=max_len),
        SimpleRNN(64, activation='tanh'),
        Dense(1, activation='sigmoid')
    ])
    return model

def main():
    """
    Main function to train and evaluate the RNN model.
    """
    # Model parameters
    num_words = 10000
    max_len = 100
    embedding_dim = 32

    # Load and preprocess data
    (X_train, y_train), (X_test, y_test) = imdb.load_data(num_words=num_words)
    X_train = pad_sequences(X_train, maxlen=max_len)
    X_test = pad_sequences(X_test, maxlen=max_len)

    # Build, compile, and train the model
    model = build_rnn_model(num_words, embedding_dim, max_len)
    model.compile(optimizer='adam',
                  loss='binary_crossentropy',
                  metrics=['accuracy'])

    print("Training RNN model on IMDB dataset...")
    model.fit(X_train, y_train, epochs=3, batch_size=128, validation_split=0.2)

    # Evaluate the model
    print("\nEvaluating model on test data...")
    loss, accuracy = model.evaluate(X_test, y_test)
    print(f"Test Accuracy: {accuracy:.4f}")

if __name__ == "__main__":
    main()
