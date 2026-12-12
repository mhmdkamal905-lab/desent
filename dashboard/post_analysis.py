import plotly.express as px
import streamlit as st

from src.analytics.sentiment import (
    prepare_analysis_data,
    sentiment_summary,
    post_performance,
    timeline_performance
)

from src.analytics.keywords import extract_keywords


def render_post_analysis(source_data):

    st.markdown("## Instagram Post Intelligence")
    st.caption(
        "Analisis performa komentar, respons audiens, dan tren sentimen."
    )

    try:
        data = prepare_analysis_data(source_data)
    except Exception as error:
        st.error(f"Gagal memproses data: {error}")
        return

    # FILTER TANGGAL
    if "created_at" in data.columns:
        dates = data["created_at"].dropna()

        if not dates.empty:
            min_date = dates.min().date()
            max_date = dates.max().date()

            selected_dates = st.date_input(
                "Filter periode analisis",
                value=(min_date, max_date)
            )

            if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
                start_date, end_date = selected_dates

                data = data[
                    data["created_at"].dt.date.between(
                        start_date, end_date
                    )
                    | data["created_at"].isna()
                ]

    if data.empty:
        st.warning("Tidak ada data pada periode yang dipilih.")
        return

    summary = sentiment_summary(data)

    # KPI
    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Comments", f"{summary['total']:,}")
    c2.metric(
        "Positive",
        f"{summary['positive']:,}",
        f"{summary['positive_rate']:.1f}%"
    )
    c3.metric(
        "Negative",
        f"{summary['negative']:,}",
        f"{summary['negative_rate']:.1f}%"
    )
    c4.metric(
        "Neutral",
        f"{summary['neutral']:,}",
        f"{summary['neutral_rate']:.1f}%"
    )

    st.divider()

    # SENTIMENT DISTRIBUTION
    left, right = st.columns(2)

    with left:
        st.markdown("### Sentiment Distribution")

        pie_data = {
            "Sentiment": ["Positive", "Negative", "Neutral"],
            "Total": [
                summary["positive"],
                summary["negative"],
                summary["neutral"]
            ]
        }

        fig = px.pie(
            pie_data,
            names="Sentiment",
            values="Total",
            hole=0.65,
            color="Sentiment",
            color_discrete_map={
                "Positive": "#22c55e",
                "Negative": "#ef4444",
                "Neutral": "#64748b"
            }
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.markdown("### Sentiment Timeline")

        timeline = timeline_performance(data)

        if not timeline.empty:
            fig = px.line(
                timeline,
                x="date",
                y="total",
                color="sentiment",
                markers=True,
                color_discrete_map={
                    "Positive": "#22c55e",
                    "Negative": "#ef4444",
                    "Neutral": "#94a3b8"
                }
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                xaxis_title="Tanggal",
                yaxis_title="Jumlah komentar"
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Data tanggal komentar belum tersedia.")

    st.divider()

    # POST PERFORMANCE
    st.markdown("### Post Performance")

    performance = post_performance(data)

    st.dataframe(
        performance,
        use_container_width=True,
        hide_index=True,
        column_config={
            "post_id": "Post ID",
            "caption": "Caption",
            "total_comments": "Total Comments",
            "positive": "Positive",
            "negative": "Negative",
            "neutral": "Neutral",
            "positive_rate": st.column_config.NumberColumn(
                "Positive Rate", format="%.1f%%"
            ),
            "negative_rate": st.column_config.NumberColumn(
                "Negative Rate", format="%.1f%%"
            )
        }
    )

    st.markdown("### Compare Posts")

    selected_post = st.selectbox(
        "Pilih postingan",
        performance["post_id"].tolist()
    )

    selected = data[data["post_id"] == selected_post]

    st.info(
        f"Post ID: {selected_post} | "
        f"Jumlah komentar: {len(selected)}"
    )

    # KEYWORD ANALYSIS
    st.divider()
    st.markdown("### Audience Keyword Intelligence")

    sentiment_filter = st.selectbox(
        "Kategori kata",
        ["All", "Positive", "Negative", "Neutral"]
    )

    keywords = extract_keywords(
        selected,
        sentiment=sentiment_filter,
        limit=15
    )

    if not keywords.empty:
        fig = px.bar(
            keywords.sort_values("frequency"),
            x="frequency",
            y="keyword",
            orientation="h",
            color="frequency",
            color_continuous_scale="Purples"
        )

        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            xaxis_title="Frekuensi",
            yaxis_title="Kata"
        )

        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Belum ada kata yang dapat dianalisis.")

    # COMMENT TABLE
    st.divider()
    st.markdown("### Comments Explorer")

    st.dataframe(
        selected[
            [
                column for column in [
                    "comment",
                    "sentiment",
                    "created_at",
                    "like_count",
                    "username"
                ]
                if column in selected.columns
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Post Analysis CSV",
        data=selected.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"desent_{selected_post}_analysis.csv",
        mime="text/csv"
    )