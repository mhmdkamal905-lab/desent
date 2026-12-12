import io
from datetime import datetime

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


from dashboard.post_analysis import render_post_analysis
from config import APP_NAME, APP_VERSION, SAMPLE_DATA_DIR
from src.models.training import train_all_models
from src.models.prediction import predict_sentiment, predict_batch, load_model
from src.models.evaluation import load_evaluation

st.set_page_config(
    page_title="DESENT | Instagram Sentiment Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


from dashboard.theme import (
    apply_theme,
    metric_card,
    page_header,
    topbar
)

apply_theme()


# =========================================================
# SESSION STATE
# =========================================================

if "dataset" not in st.session_state:
    st.session_state.dataset = pd.DataFrame()

if "training_result" not in st.session_state:
    st.session_state.training_result = None

if "prediction_data" not in st.session_state:
    st.session_state.prediction_data = pd.DataFrame()

# =========================================================
# CUSTOM DESIGN
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #0b1020;
    color: #e8ecf7;
}

[data-testid="stSidebar"] {
    background: #10172a;
    border-right: 1px solid #26314b;
}

[data-testid="stSidebar"] * {
    color: #e8ecf7;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -1px;
    margin-bottom: 2px;
}

.subtitle {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 25px;
}

.section-title {
    color: #f1f5f9;
    font-size: 20px;
    font-weight: 700;
    margin-top: 14px;
    margin-bottom: 12px;
}

.metric-card {
    background: linear-gradient(145deg, #17213a, #111a30);
    border: 1px solid #293653;
    border-radius: 15px;
    padding: 20px;
    min-height: 120px;
}

.metric-label {
    color: #9ba9c3;
    font-size: 13px;
    font-weight: 600;
}

.metric-value {
    color: #ffffff;
    font-size: 29px;
    font-weight: 800;
    margin-top: 9px;
}

.metric-note {
    color: #8190ac;
    font-size: 11px;
    margin-top: 4px;
}

.panel {
    background: #131d33;
    border: 1px solid #293653;
    border-radius: 15px;
    padding: 20px;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 2px;
    color: #a78bfa;
}

.brand-caption {
    color: #8492ad;
    font-size: 11px;
    margin-bottom: 25px;
}

div[data-testid="stMetric"] {
    background: #17213a;
    border: 1px solid #293653;
    padding: 15px;
    border-radius: 12px;
}

.stButton > button {
    border-radius: 9px;
    border: 1px solid #6d5ce7;
    background: #6655df;
    color: white;
    font-weight: 700;
}

.stButton > button:hover {
    background: #7c6cf0;
    color: white;
    border-color: #8b7df5;
}

.stDownloadButton > button {
    border-radius: 9px;
    background: #1e2c49;
    color: white;
    border: 1px solid #354568;
}

[data-testid="stDataFrame"] {
    border: 1px solid #293653;
    border-radius: 10px;
}

hr {
    border-color: #26314b;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# HELPER FUNCTIONS
# =========================================================

def metric_card(label, value, note="", icon="📊"):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">
                {icon} &nbsp; {label}
            </div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def load_uploaded_file(uploaded_file):
    if uploaded_file is None:
        return None

    name = uploaded_file.name.lower()

    if name.endswith(".csv"):
        return pd.read_csv(uploaded_file)

    if name.endswith((".xlsx", ".xls")):
        return pd.read_excel(uploaded_file)

    raise ValueError("Format file tidak didukung.")


def sentiment_chart(data):
    counts = (
        data["sentiment"]
        .value_counts()
        .reindex(["Positive", "Negative", "Neutral"], fill_value=0)
        .reset_index()
    )
    counts.columns = ["Sentiment", "Total"]

    fig = px.pie(
        counts,
        names="Sentiment",
        values="Total",
        hole=0.68,
        color="Sentiment",
        color_discrete_map={
            "Positive": "#22c55e",
            "Negative": "#ef4444",
            "Neutral": "#64748b"
        }
    )

    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e8ecf7",
        legend_title_text="Sentimen",
        margin=dict(t=15, b=15, l=10, r=10)
    )
    return fig


def prepare_sentiment_data(data):
    if data.empty or "sentiment" not in data.columns:
        return pd.DataFrame()

    result = data.copy()
    result["sentiment"] = (
        result["sentiment"].astype(str).str.capitalize()
    )

    return result[
        result["sentiment"].isin(
            ["Positive", "Negative", "Neutral"]
        )
    ]


def export_excel(data):
    output = io.BytesIO()

    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        data.to_excel(
            writer,
            index=False,
            sheet_name="DESENT Results"
        )

    output.seek(0)
    return output


# =========================================================
# SIDEBAR
# =========================================================



with st.sidebar:
    st.markdown(
        '<div class="brand">DESENT.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-caption">INSTAGRAM SENTIMENT INTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    MENU_ITEMS = [
        "Overview",
        "Import Comments",
        "Train Model",
        "Predict Sentiment",
        "Model Evaluation",
        "Post Analysis",
        "Word Analysis",
        "Reports"
    ]

    MENU_LABELS = {
        "Overview": "🏠  Overview",
        "Import Comments": "📥  Import Comments",
        "Train Model": "🧠  Train Model",
        "Predict Sentiment": "🔍  Predict Sentiment",
        "Model Evaluation": "📊  Model Evaluation",
        "Post Analysis": "📱  Post Analysis",
        "Word Analysis": "💡  Word Analysis",
        "Reports": "📑  Reports"
    }

    if "selected_page" not in st.session_state:
        st.session_state.selected_page = "Overview"

    page = st.radio(
        "MAIN MENU",
        MENU_ITEMS,
        key="selected_page",
        format_func=lambda x: MENU_LABELS.get(x, x),
        label_visibility="visible"
    )

    st.markdown("---")

    st.caption(f"Version {APP_VERSION}")
    st.caption("Developed with Python & Machine Learning")

# =========================================================
# HEADER
# =========================================================

st.markdown(
    f'<div class="main-title">{page}</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Instagram Sentiment Intelligence Platform · DESENT</div>',
    unsafe_allow_html=True
)

dataset = st.session_state.dataset


# =========================================================
# 1. OVERVIEW - DESENT DASHBOARD
# =========================================================

if page == "Overview":

    # -----------------------------------------------------
    # PREPARE DATA
    # -----------------------------------------------------

    sentiment_data = prepare_sentiment_data(dataset)

    total = len(dataset)
    analyzed_total = len(sentiment_data)

    positive = 0
    negative = 0
    neutral = 0

    if analyzed_total > 0:
        counts = sentiment_data["sentiment"].value_counts()

        positive = int(counts.get("Positive", 0))
        negative = int(counts.get("Negative", 0))
        neutral = int(counts.get("Neutral", 0))

    # -----------------------------------------------------
    # METRIC CARDS
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-title">Dashboard Overview</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "TOTAL COMMENTS",
            f"{total:,}",
            "Seluruh komentar tersedia",
            "💬"
        )

    with c2:
        metric_card(
            "POSITIVE",
            f"{positive:,}",
            "Sentimen positif",
            "😊"
        )

    with c3:
        metric_card(
            "NEGATIVE",
            f"{negative:,}",
            "Sentimen negatif",
            "⚠️"
        )

    with c4:
        metric_card(
            "NEUTRAL",
            f"{neutral:,}",
            "Sentimen netral",
            "◉"
        )

    # -----------------------------------------------------
    # SENTIMENT INTELLIGENCE
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-title">'
        'Sentiment Intelligence Overview'
        '</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns([1.1, 1])

    # -----------------------------------------------------
    # LEFT: SENTIMENT DISTRIBUTION
    # -----------------------------------------------------

    with left:

        st.markdown(
            '<div class="panel">',
            unsafe_allow_html=True
        )

        st.markdown("**Distribusi Sentimen**")

        if analyzed_total > 0:

            st.plotly_chart(
                sentiment_chart(sentiment_data),
                use_container_width=True,
                config={"displayModeBar": False}
            )

        else:

            st.info(
                "Belum ada data sentimen. "
                "Import komentar terlebih dahulu."
            )

        st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------------------------------
    # RIGHT: SENTIMENT SUMMARY
    # -----------------------------------------------------

    with right:

        st.markdown(
            '<div class="panel">',
            unsafe_allow_html=True
        )

        st.markdown("**Ringkasan Analisis**")

        if analyzed_total > 0:

            positive_rate = (
                positive / analyzed_total
            ) * 100

            negative_rate = (
                negative / analyzed_total
            ) * 100

            neutral_rate = (
                neutral / analyzed_total
            ) * 100

            st.metric(
                "Positive Rate",
                f"{positive_rate:.1f}%"
            )

            st.metric(
                "Negative Rate",
                f"{negative_rate:.1f}%"
            )

            st.metric(
                "Neutral Rate",
                f"{neutral_rate:.1f}%"
            )

            st.markdown("---")

            st.caption(
                f"Total komentar dianalisis: "
                f"{analyzed_total:,}"
            )

        else:

            st.info(
                "Menunggu dataset untuk dianalisis."
            )

        st.markdown("</div>", unsafe_allow_html=True)

    # -----------------------------------------------------
    # RECENT COMMENTS
    # -----------------------------------------------------

    st.markdown(
        '<div class="section-title">Recent Comments</div>',
        unsafe_allow_html=True
    )

    if not dataset.empty:

        display_columns = dataset.columns.tolist()

        st.dataframe(
            dataset[display_columns].tail(10),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "Belum ada komentar. "
            "Buka menu Import Comments."
        )

    # -----------------------------------------------------
    # DASHBOARD FOOTNOTE
    # -----------------------------------------------------

    st.caption(
        "DESENT Sentiment Intelligence · "
        "Analisis komentar Instagram berbasis NLP "
        "dan Machine Learning."
    )


# =========================================================
# 2. IMPORT COMMENTS
# =========================================================

elif page == "Import Comments":

    st.markdown("### Import Dataset Instagram")
    st.write(
        "Unggah file CSV atau Excel. Untuk pelatihan model, "
        "dataset harus memiliki kolom `comment` dan `sentiment`."
    )

    uploaded = st.file_uploader(
        "Pilih file dataset",
        type=["csv", "xlsx", "xls"]
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Load Sample Dataset", use_container_width=True):
            sample_path = SAMPLE_DATA_DIR / "instagram_comments.csv"

            if sample_path.exists():
                st.session_state.dataset = pd.read_csv(sample_path)
                st.success("Sample dataset berhasil dimuat.")
                st.rerun()
            else:
                st.error("File sample tidak ditemukan.")

    with col2:
        if st.button("Clear Dataset", use_container_width=True):
            st.session_state.dataset = pd.DataFrame()
            st.session_state.prediction_data = pd.DataFrame()
            st.rerun()

    if uploaded:
        try:
            imported = load_uploaded_file(uploaded)

            if "comment" not in imported.columns:
                st.error("File wajib memiliki kolom comment.")
            else:
                st.session_state.dataset = imported
                st.success(
                    f"Berhasil mengimpor {len(imported):,} baris data."
                )
        except Exception as error:
            st.error(f"Gagal membaca file: {error}")

    if not st.session_state.dataset.empty:
        st.markdown("### Dataset Preview")
        st.dataframe(
            st.session_state.dataset.head(100),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Jumlah baris: {len(st.session_state.dataset):,} | "
            f"Kolom: {len(st.session_state.dataset.columns)}"
        )

# =========================================================
# 3. TRAIN MODEL
# =========================================================

elif page == "Train Model":

    st.markdown("### Machine Learning Training")
    st.write(
        "DESENT membandingkan Naive Bayes, Logistic Regression, "
        "dan Linear SVM."
    )

    if dataset.empty:
        st.warning("Import dataset terlebih dahulu.")
    elif not {"comment", "sentiment"}.issubset(dataset.columns):
        st.error("Dataset harus memiliki kolom comment dan sentiment.")
    else:
        st.dataframe(
            dataset[["comment", "sentiment"]].head(10),
            use_container_width=True,
            hide_index=True
        )

        if st.button("Start Model Training", use_container_width=True):
            try:
                with st.spinner("Sedang melatih model..."):
                    result = train_all_models(dataset)

                st.session_state.training_result = result["summary"]
                st.success(
                    "Pelatihan selesai. Model terbaik: "
                    + result["summary"]["best_model"]
                )
                st.rerun()

            except Exception as error:
                st.error(f"Training gagal: {error}")

    result = st.session_state.training_result

    if result:
        st.markdown("### Training Result")

        st.metric("Best Model", result["best_model"])
        st.metric("Total Dataset", result["total_data"])
        st.metric("Training Data", result["training_size"])
        st.metric("Testing Data", result["testing_size"])

        comparison = pd.DataFrame(result["metrics"])
        st.dataframe(
            comparison[
                ["model", "accuracy", "precision", "recall", "f1_score"]
            ],
            use_container_width=True,
            hide_index=True
        )

# =========================================================
# 4. PREDICT SENTIMENT
# =========================================================

elif page == "Predict Sentiment":

    st.markdown("### Sentiment Prediction")
    mode = st.radio(
        "Pilih metode prediksi",
        ["Single Comment", "Batch Prediction"],
        horizontal=True
    )

    if mode == "Single Comment":
        comment = st.text_area(
            "Masukkan komentar Instagram",
            placeholder="Contoh: Produknya bagus sekali, saya sangat suka! 😍",
            height=130
        )

        if st.button("Analyze Sentiment", use_container_width=True):
            if not comment.strip():
                st.warning("Masukkan komentar terlebih dahulu.")
            else:
                try:
                    result = predict_sentiment(comment)

                    st.markdown("### Prediction Result")

                    sentiment = result["sentiment"]
                    st.success(f"Sentiment: {sentiment}")

                    if result["confidence"] is not None:
                        st.metric(
                            "Model Confidence",
                            f"{result['confidence'] * 100:.2f}%"
                        )
                        st.caption(
                            "Nilai ini merupakan probabilitas keluaran model, "
                            "bukan jaminan kebenaran prediksi."
                        )

                    st.write("**Komentar:**", result["comment"])
                    st.write("**Teks setelah preprocessing:**")
                    st.code(result["processed"] or "(kosong)")

                except Exception as error:
                    st.error(str(error))

    else:
        st.write("Unggah CSV/Excel dengan kolom `comment`.")

        batch_file = st.file_uploader(
            "Upload komentar untuk prediksi",
            type=["csv", "xlsx"],
            key="batch_file"
        )

        if batch_file:
            try:
                batch_df = load_uploaded_file(batch_file)

                if "comment" not in batch_df.columns:
                    st.error("Kolom comment tidak ditemukan.")
                elif st.button("Run Batch Prediction"):
                    with st.spinner("Menganalisis seluruh komentar..."):
                        predictions = predict_batch(batch_df["comment"])
                        output = batch_df.reset_index(drop=True).copy()
                        output["predicted_sentiment"] = predictions["sentiment"]
                        output["confidence"] = predictions["confidence"]

                        st.session_state.prediction_data = output

                    st.success("Prediksi batch selesai.")
            except Exception as error:
                st.error(f"Batch prediction gagal: {error}")

        if not st.session_state.prediction_data.empty:
            st.dataframe(
                st.session_state.prediction_data,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "Download Prediction CSV",
                st.session_state.prediction_data.to_csv(index=False).encode("utf-8-sig"),
                file_name="desent_predictions.csv",
                mime="text/csv"
            )

# =========================================================
# 5. MODEL EVALUATION
# =========================================================

elif page == "Model Evaluation":

    result = st.session_state.training_result or load_evaluation()

    if not result:
        st.warning("Belum ada hasil training. Latih model terlebih dahulu.")
    else:
        st.markdown("### Model Performance")

        metrics = pd.DataFrame(result["metrics"])

        display = metrics[
            ["model", "accuracy", "precision", "recall", "f1_score"]
        ].copy()

        display.columns = [
            "Model", "Accuracy", "Precision", "Recall", "F1 Score"
        ]

        st.dataframe(
            display.style.format({
                "Accuracy": "{:.3f}",
                "Precision": "{:.3f}",
                "Recall": "{:.3f}",
                "F1 Score": "{:.3f}"
            }),
            use_container_width=True,
            hide_index=True
        )

        chart_data = metrics.melt(
            id_vars="model",
            value_vars=["accuracy", "precision", "recall", "f1_score"],
            var_name="Metric",
            value_name="Score"
        )

        fig = px.bar(
            chart_data,
            x="model",
            y="Score",
            color="Metric",
            barmode="group",
            title="Model Comparison",
            color_discrete_sequence=["#8b5cf6", "#22c55e", "#38bdf8", "#f59e0b"]
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#e8ecf7",
            yaxis_range=[0, 1],
            margin=dict(t=50, b=20)
        )

        st.plotly_chart(fig, use_container_width=True)

        best = result["best_result"]

        st.markdown("### Best Model Confusion Matrix")
        st.write(f"Model terbaik: **{best['model']}**")

        matrix = pd.DataFrame(
            best["confusion_matrix"],
            index=best["labels"],
            columns=best["labels"]
        )

        fig_matrix = px.imshow(
            matrix,
            text_auto=True,
            aspect="auto",
            color_continuous_scale="Purples",
            labels={
                "x": "Predicted",
                "y": "Actual",
                "color": "Jumlah"
            }
        )

        fig_matrix.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#e8ecf7"
        )

        st.plotly_chart(fig_matrix, use_container_width=True)

        st.markdown("### Classification Report")

        report = pd.DataFrame(best["classification_report"]).T
        st.dataframe(
            report.style.format("{:.3f}"),
            use_container_width=True
        )

        st.caption(
            "Evaluasi ini menggunakan satu pembagian train-test. "
            "Gunakan dataset yang lebih besar dan validasi silang "
            "sebelum menilai kesiapan model untuk penggunaan nyata."
        )

# =========================================================
# 6. WORD ANALYSIS
# =========================================================

elif page == "Word Analysis":

    st.markdown("### Keyword Intelligence")

    if dataset.empty or "comment" not in dataset.columns:
        st.warning("Import komentar terlebih dahulu.")
    else:
        from collections import Counter
        from src.preprocessing.cleaning import clean_text
        from src.preprocessing.normalizer import normalize_text

        sentiment_filter = st.selectbox(
            "Pilih kategori sentimen",
            ["All", "Positive", "Negative", "Neutral"]
        )

        word_data = dataset.copy()

        if sentiment_filter != "All" and "sentiment" in word_data.columns:
            word_data = word_data[
                word_data["sentiment"].astype(str).str.capitalize()
                == sentiment_filter
            ]

        all_words = []

        for comment in word_data["comment"].dropna().astype(str):
            processed = normalize_text(clean_text(comment))
            all_words.extend(processed.split())

        # Buang kata yang terlalu pendek
        all_words = [
            word for word in all_words
            if len(word) > 2
        ]

        frequencies = Counter(all_words).most_common(20)

        if frequencies:
            word_df = pd.DataFrame(
                frequencies,
                columns=["Keyword", "Frequency"]
            )

            fig = px.bar(
                word_df.sort_values("Frequency"),
                x="Frequency",
                y="Keyword",
                orientation="h",
                title="Top 20 Keywords",
                color="Frequency",
                color_continuous_scale="Purples"
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#e8ecf7"
            )

            st.plotly_chart(fig, use_container_width=True)
            st.dataframe(word_df, use_container_width=True, hide_index=True)
        else:
            st.info("Belum ditemukan kata yang dapat dianalisis.")


# =========================================================
# POST ANALYSIS
# =========================================================

elif page == "Post Analysis":

    if st.session_state.dataset.empty:
        st.warning(
            "Silakan import dataset komentar Instagram terlebih dahulu."
        )
    else:
        render_post_analysis(st.session_state.dataset)



# =========================================================
# 7. REPORTS
# =========================================================

elif page == "Reports":

    st.markdown("### DESENT Reports")

    if dataset.empty and st.session_state.prediction_data.empty:
        st.info("Belum ada data untuk dibuat laporan.")
    else:
        report_source = (
            st.session_state.prediction_data
            if not st.session_state.prediction_data.empty
            else dataset
        )

        st.metric("Total Records", f"{len(report_source):,}")

        st.dataframe(
            report_source.head(100),
            use_container_width=True,
            hide_index=True
        )

        csv_data = report_source.to_csv(index=False).encode("utf-8-sig")

        st.download_button(
            "Download CSV Report",
            data=csv_data,
            file_name="desent_report.csv",
            mime="text/csv",
            use_container_width=True
        )

        excel_data = export_excel(report_source)

        st.download_button(
            "Download Excel Report",
            data=excel_data,
            file_name="desent_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")
st.caption(
    f"DESENT v{APP_VERSION} · By Mr. Kamal · "
    f"© {datetime.now().year}"
)