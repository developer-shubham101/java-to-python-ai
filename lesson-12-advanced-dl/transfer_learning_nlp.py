# Lesson 12: Deep Learning Advanced - CNNs, RNNs & Transfer Learning
# Transfer Learning in NLP with Hugging Face Transformers

# This script demonstrates how to use a pre-trained model from the Hugging Face
# Transformers library for a simple NLP task (sentiment analysis).
#
# To run this script:
# python -m lesson-12-advanced-dl.transfer_learning_nlp

from transformers import pipeline

def main():
    """
    Main function to perform sentiment analysis using a pre-trained pipeline.
    """
    # Load the pre-trained sentiment analysis pipeline
    # This will download the model on the first run
    print("Loading sentiment analysis pipeline from Hugging Face...")
    try:
        nlp = pipeline("sentiment-analysis")
        print("Pipeline loaded successfully.")
    except Exception as e:
        print(f"Failed to load the pipeline. Please ensure you have an internet connection.")
        print(f"Error: {e}")
        return

    # Perform sentiment analysis on an example sentence
    text = "This course is absolutely amazing!"
    print(f"\nAnalyzing sentiment for text: '{text}'")
    result = nlp(text)

    # Print the result
    print("\nAnalysis Result:")
    print(result)

if __name__ == "__main__":
    main()
