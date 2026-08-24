import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. Load Dataset
# ==========================================

df = pd.read_csv("cases.csv")


# ==========================================
# 2. Combine Text Information
# ==========================================

df["combined_text"] = (
    df["symptom"].fillna("") + " " +
    df["topology_note"].fillna("") + " " +
    df["show_outputs"].fillna("")
)


# ==========================================
# 3. Create TF-IDF Vectors
# ==========================================

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english"
)

vectors = vectorizer.fit_transform(
    df["combined_text"]
)


# ==========================================
# 4. Evaluate All 30 Cases
# ==========================================

correct = 0
total = len(df)

results = []


for i in range(total):

    # Current case is the test case
    test_vector = vectors[i]

    # Compare with all cases
    similarities = cosine_similarity(
        test_vector,
        vectors
    )[0]

    # Do NOT compare case with itself
    similarities[i] = -1

    # Find most similar different case
    best_index = similarities.argmax()

    predicted_concept = df.iloc[best_index]["concept_tag"]
    actual_concept = df.iloc[i]["concept_tag"]

    predicted_case = df.iloc[best_index]["case_id"]
    actual_case = df.iloc[i]["case_id"]


    # ======================================
    # Check Concept Match
    # ======================================

    if predicted_concept == actual_concept:
        correct += 1
        status = "CORRECT"
    else:
        status = "WRONG"


    results.append({
        "Actual Case": actual_case,
        "Predicted Case": predicted_case,
        "Actual Concept": actual_concept,
        "Predicted Concept": predicted_concept,
        "Similarity": similarities[best_index],
        "Status": status
    })


# ==========================================
# 5. Calculate Accuracy
# ==========================================

accuracy = (correct / total) * 100


# ==========================================
# 6. Print Results
# ==========================================

print("\n==========================================")
print(" NETWORK FAULT DIAGNOSIS EVALUATION")
print("==========================================")

print("\nTotal Cases :", total)
print("Correct     :", correct)
print("Incorrect   :", total - correct)

print(
    "\nConcept Matching Accuracy:",
    round(accuracy, 2),
    "%"
)


# ==========================================
# 7. Print Every Case
# ==========================================

print("\n==========================================")
print(" CASE-WISE RESULTS")
print("==========================================")

for result in results:

    print(
        f"{result['Actual Case']} | "
        f"Predicted: {result['Predicted Case']} | "
        f"Actual Concept: {result['Actual Concept']} | "
        f"Predicted Concept: {result['Predicted Concept']} | "
        f"Similarity: {result['Similarity'] * 100:.2f}% | "
        f"{result['Status']}"
    )