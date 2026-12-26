# Book Recommendation System

An end-to-end Machine Learning project that recommends similar books and showcases top-rated classics using the **Book-Crossing** dataset and a **Streamlit** web app.

> Built as a first end-to-end ML project focusing on clean data exploration, explainable algorithms (no Deep Learning), and beginner-friendly open-source practices.

## Live Demo

Try it live: **[astha-book-recommender.streamlit.app](https://astha-book-recommender.streamlit.app/)**

## Features

- **Popular Top 50 Tab:** Ranks widely-read classics by average *explicit* rating (`1–10`) among books with at least `100` ratings (solving the cold-start problem for new visitors).
- **Book Similarity Recommender:** Uses **Item-Based Collaborative Filtering** with **Cosine Similarity** to suggest 5 similar books based purely on reader rating patterns — no genres or plot summaries required.
- **Interactive Web App:** Searchable dropdown of 706 books, side-by-side book cards with cover images, authors, and similarity scores built with **Streamlit**.

## Key Data Insights (EDA)

- Over **62% of ratings** (`>700,000` rows) in `Ratings.csv` are **`0`**, representing implicit interactions rather than 0-star reviews — separating explicit (`1–10`) ratings prevented artificially crushed averages.
- **Positivity bias:** Among explicit ratings, `8` is the most frequent score, followed by `10` and `7`.
- **Most-rated ≠ best-rated:** Filtering out books with too few ratings prevented 1-rating `10/10` outliers and noisy high-count titles (like *Wild Animus*) from dominating the Top 50.
- **Data cleaning:** Handled missing `Book-Author`, `Publisher`, and `Image-URL-L` values, removed 3 corrupted rows in `Books.csv` where publisher text spilled into `Year-Of-Publication`, and verified zero exact duplicate rows.

## How It Works

```text
Raw CSVs (Books, Ratings, Users)
        ↓
Data Cleaning & Exploratory Data Analysis (notebooks/book.ipynb)
        ↓
Layer 1: Popularity-Based Top 50 (explicit ratings >= 100)
Layer 2: Active Users (>200 ratings) + Famous Books (>=50 ratings)
         → Book × User Pivot Table (706 × 810)
         → Cosine Similarity Matrix (706 × 706)
        ↓
Exported Artifacts (models/*.pkl)
        ↓
Streamlit Web App (app.py)
```

## Tech Stack

- **Language:** Python 3.13
- **Data & Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn (`cosine_similarity`)
- **Web App:** Streamlit

## Project Structure

```text
book-recommendation-system/
├── data/                  # Local CSV datasets (ignored by Git)
├── models/                # Precomputed pickle artifacts (~9 MB)
│   ├── book_info.pkl
│   ├── popular.pkl
│   ├── pt.pkl
│   └── similarity_scores.pkl
├── notebooks/
│   └── book.ipynb         # Data cleaning, EDA, and model building
├── app.py                 # Streamlit web application
├── requirements.txt       # Python dependencies
├── .gitignore
└── README.md
```

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/asthashukla0126-hub/book-recommendation-system.git
   cd book-recommendation-system
   ```

2. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Run the Streamlit app** *(no dataset download needed — precomputed `models/*.pkl` files are included!)*:
   ```bash
   python -m streamlit run app.py
   ```

4. *(Optional)* **Re-run the notebook:**
   Download the [Book Recommendation Dataset on Kaggle](https://www.kaggle.com/datasets/arashnic/book-recommendation-dataset), extract `Books.csv`, `Ratings.csv`, and `Users.csv` into `data/`, and open `notebooks/book.ipynb`.

## Known Limitations

- **Catalog size:** Collaborative filtering covers the **706** most-rated books by active readers; newer (post-2004) or niche books are not included.
- **Duplicate editions:** The same book can appear under slightly different titles (e.g., *Harry Potter and the Sorcerer's Stone (Book 1)* vs. *(Paperback)*).
- **Missing/blank book covers:** Some older Amazon image URLs return blank images or fail to load.
- **HTML entities & encoding quirks:** A few titles contain raw HTML text like `&amp;` (e.g., *Angels &amp; Demons*) or encoding artifacts.
- **Implicit `0`s in similarity matrix:** The `706 × 810` pivot table includes `0` entries alongside explicit `1–10` ratings.

## Future Improvements

See our [GitHub Issues](../../issues) for beginner-friendly ways to contribute!

## Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request.