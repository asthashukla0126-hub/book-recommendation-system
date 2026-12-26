import pickle
import numpy as np
import streamlit as st

# Page title & wide layout (must be the first Streamlit command!)
st.set_page_config(page_title="Book Recommendation System", layout="wide")


@st.cache_data
def load_artifacts():
    with open("models/popular.pkl", "rb") as f:
        popular_df = pickle.load(f)
    with open("models/pt.pkl", "rb") as f:
        pt = pickle.load(f)
    with open("models/book_info.pkl", "rb") as f:
        book_info = pickle.load(f)
    with open("models/similarity_scores.pkl", "rb") as f:
        similarity_scores = pickle.load(f)
    return popular_df, pt, book_info, similarity_scores


popular_df, pt, book_info, similarity_scores = load_artifacts()


def recommend(book_name):
    index = np.where(pt.index == book_name)[0][0]
    scores_with_index = list(enumerate(similarity_scores[index]))
    sorted_scores = sorted(scores_with_index, key=lambda x: x[1], reverse=True)
    top_5 = sorted_scores[1:6]

    recommendations = []
    for book_idx, score in top_5:
        title = pt.index[book_idx]
        row = book_info[book_info["Book-Title"] == title].iloc[0]
        recommendations.append({
            "title": title,
            "author": row["Book-Author"],
            "image_url": row["Image-URL-L"],
            "score": score,
        })
    return recommendations


# --- User Interface ---
# --- User Interface ---
st.title("Book Recommendation System")
st.write("Discover books similar to your favorites or browse the highest-rated classics.")

tab1, tab2 = st.tabs(["Recommend Books", "Popular Top 50"])

with tab1:
    selected_book = st.selectbox(
        "Choose or search a book title:",
        options=pt.index.tolist(),
    )

    if st.button("Recommend Similar Books"):
        results = recommend(selected_book)
        st.subheader(f"Books similar to '{selected_book}':")

        cols = st.columns(5)
        for col, book in zip(cols, results):
            with col:
                if isinstance(book["image_url"], str) and book["image_url"].startswith("http"):
                    st.image(book["image_url"])
                st.markdown(f"**{book['title']}**")
                st.caption(f"by {book['author']}")
                st.caption(f"Similarity: {book['score']:.3f}")

with tab2:
    st.subheader("Top 50 Most Popular Books")
    st.write("Ranked by average explicit rating (1–10) among books with at least 100 ratings.")

    for start in range(0, len(popular_df), 5):
        cols = st.columns(5)
        chunk = popular_df.iloc[start : start + 5]
        for col, (_, row) in zip(cols, chunk.iterrows()):
            with col:
                image_url = row["Image-URL-L"]
                if isinstance(image_url, str) and image_url.startswith("http"):
                    st.image(image_url)
                st.markdown(f"**{row['Book-Title']}**")
                st.caption(f"by {row['Book-Author']}")
                st.caption(f"⭐ {row['avg_rating']:.2f} / 10 ({int(row['num_ratings'])} ratings)")