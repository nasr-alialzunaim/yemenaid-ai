import requests
import streamlit as st

API_BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="YemenAid AI", layout="wide")

st.title("YemenAid AI")
st.caption("AI-assisted humanitarian case triage for local aid teams in Yemen.")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Analyze Case", "Cases", "Duplicate Check", "About"],
)


def api_get(path: str):
    response = requests.get(f"{API_BASE_URL}{path}", timeout=30)
    response.raise_for_status()
    return response.json()


def api_post(path: str, payload: dict):
    response = requests.post(f"{API_BASE_URL}{path}", json=payload, timeout=60)
    response.raise_for_status()
    return response.json()


if page == "Dashboard":
    st.header("Dashboard")

    try:
        summary = api_get("/api/dashboard/summary")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total cases", summary["total_cases"])
        col2.metric("Critical", summary["critical_cases"])
        col3.metric("High priority", summary["high_priority_cases"])
        col4.metric("Average risk", summary["average_risk_score"])

        col_left, col_right = st.columns(2)

        with col_left:
            st.subheader("Top locations")
            st.dataframe(summary["top_locations"], use_container_width=True)

        with col_right:
            st.subheader("Top needs")
            st.dataframe(summary["top_needs"], use_container_width=True)

    except Exception as exc:
        st.error(f"Unable to load dashboard. Make sure the backend is running. Details: {exc}")


elif page == "Analyze Case":
    st.header("Analyze Humanitarian Case")

    source = st.selectbox("Source", ["manual", "whatsapp", "phone", "field_visit", "social_media"])

    raw_text = st.text_area(
        "Aid request text",
        height=260,
        placeholder="الصق نص الحالة هنا...",
    )

    if st.button("Analyze and Save", type="primary"):
        if len(raw_text.strip()) < 10:
            st.warning("Please enter a longer case description.")
        else:
            try:
                result = api_post(
                    "/api/cases/analyze",
                    {
                        "raw_text": raw_text,
                        "source": source,
                    },
                )

                st.success("Case analyzed and saved.")

                col1, col2, col3 = st.columns(3)
                col1.metric("Priority", result["priority"])
                col2.metric("Risk score", result["risk_score"])
                col3.metric("Family size", result["family_size"])

                if result["duplicate_warning"]:
                    st.warning(result["duplicate_warning"])

                st.subheader("Case Summary")
                st.write(result["donor_summary"])

                st.subheader("Recommended Action")
                st.write(result["recommended_action"])

                st.subheader("Needs")
                st.write(result["needs"])

                st.subheader("Red Flags")
                st.write(result["red_flags"])

                with st.expander("Full JSON"):
                    st.json(result)

            except Exception as exc:
                st.error(f"Analysis failed. Details: {exc}")


elif page == "Cases":
    st.header("Saved Cases")

    try:
        cases = api_get("/api/cases")
        st.dataframe(
            [
                {
                    "ID": item["id"],
                    "Priority": item["priority"],
                    "Risk": item["risk_score"],
                    "Location": item["location"],
                    "Family": item["family_size"],
                    "Needs": ", ".join(item["needs"]),
                    "Created": item["created_at_utc"],
                }
                for item in cases
            ],
            use_container_width=True,
        )

        selected_id = st.number_input("Case ID to view", min_value=1, step=1)

        if st.button("Load Case"):
            item = api_get(f"/api/cases/{selected_id}")
            st.json(item)

    except Exception as exc:
        st.error(f"Unable to load cases. Details: {exc}")


elif page == "Duplicate Check":
    st.header("Duplicate Check")

    raw_text = st.text_area("Text to compare", height=220)

    if st.button("Check duplicates"):
        if len(raw_text.strip()) < 10:
            st.warning("Please enter a longer text.")
        else:
            try:
                result = api_post("/api/duplicates/check", {"raw_text": raw_text})
                if result["possible_duplicate"]:
                    st.warning(f"Possible duplicate. Highest similarity: {result['highest_similarity']}%")
                else:
                    st.success(f"No strong duplicate detected. Highest similarity: {result['highest_similarity']}%")

                st.dataframe(result["candidates"], use_container_width=True)
            except Exception as exc:
                st.error(f"Duplicate check failed. Details: {exc}")


else:
    st.header("About YemenAid AI")
    st.write(
        """
        YemenAid AI is an open-source prototype for humanitarian case triage.
        It supports local aid teams by analyzing unstructured requests, scoring urgency,
        detecting duplicate cases, and generating concise donor-safe summaries.

        Human review is required before any aid decision.
        """
    )
