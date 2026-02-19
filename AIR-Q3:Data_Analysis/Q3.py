import pandas as pd 
import re 
from collections import Counter 
import matplotlib.pyplot as plt


#loading the dataset
df = pd.read_csv("patent_drawing.csv")

#Keep only rows with valid text 
df = df.dropna(subset=["text", "patent_id"])

def classify_patent(patent_id):
    """
    What im doing here is: 
    Classify patents as
    - 'Design' if the patent ID starts with a letter
    - 'Utility' if the patent ID is numeric
    """
    return "Design" if re.match(r"[A-Za-z]", str(patent_id)) else "Utility"

df["patent_type"] = df["patent_id"].apply(classify_patent)

#Text Cleaning method
def clean_text(text):
    """
    Lowercase text and remove punctuation and numbers.
    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return text.split()

# Apply text cleaning
df["tokens"] = df["text"].apply(clean_text)


# Combine all tokens across patents
all_tokens = [token for tokens in df["tokens"] for token in tokens]

# Count word frequencies
overall_counts = Counter(all_tokens)

# Get 10 most common words
top_10_terms = [word for word, _ in overall_counts.most_common(10)]

# Count frequencies by patent type
design_tokens = [token for tokens in df[df["patent_type"] == "Design"]["tokens"] for token in tokens]
utility_tokens = [token for tokens in df[df["patent_type"] == "Utility"]["tokens"] for token in tokens]

design_counts = Counter(design_tokens)
utility_counts = Counter(utility_tokens)

# Extract frequencies for plotting
design_freqs = [design_counts[word] for word in top_10_terms]
utility_freqs = [utility_counts[word] for word in top_10_terms]


plt.figure()
plt.bar(top_10_terms, design_freqs, label="Design")
plt.bar(top_10_terms, utility_freqs, bottom=design_freqs, label="Utility")
plt.xticks(rotation=45)
plt.title("Top 10 Most Common Terms (No Stop Word Removal)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.show()


#  Defining the Stop Words
stop_words = {
    "the", "and", "of", "to", "a", "in", "for", "with", "is", "on",
    "shown", "view", "figure", "fig", "illustrated", "an"
}

def remove_stop_words(tokens):
    """
    Remove common stop words from token list.
    """
    return [word for word in tokens if word not in stop_words]

df["filtered_tokens"] = df["tokens"].apply(remove_stop_words)


#Repeat Analysis After Stop Word Removal
filtered_all_tokens = [
    token for tokens in df["filtered_tokens"] for token in tokens
]

filtered_counts = Counter(filtered_all_tokens)
filtered_top_10 = [word for word, _ in filtered_counts.most_common(10)]

design_filtered = [
    token for tokens in df[df["patent_type"] == "Design"]["filtered_tokens"]
    for token in tokens
]
utility_filtered = [
    token for tokens in df[df["patent_type"] == "Utility"]["filtered_tokens"]
    for token in tokens
]

design_filtered_counts = Counter(design_filtered)
utility_filtered_counts = Counter(utility_filtered)

design_filtered_freqs = [design_filtered_counts[word] for word in filtered_top_10]
utility_filtered_freqs = [utility_filtered_counts[word] for word in filtered_top_10]



plt.figure()
plt.bar(filtered_top_10, design_filtered_freqs, label="Design")
plt.bar(filtered_top_10, utility_filtered_freqs, bottom=design_filtered_freqs, label="Utility")
plt.xticks(rotation=45)
plt.title("Top 10 Most Common Terms (Stop Words Removed)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.show()
