import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="AI Job Recommendation System",
    page_icon="💼"
)
st.markdown("""
<style>
.main-title {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
}

.subtitle {
    font-size: 18px;
    text-align: center;
    margin-bottom: 30px;
}
.job-card {
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #ddd;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">💼 AI-Powered Job Recommendation System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Find suitable jobs and identify your skill gaps.</div>',
    unsafe_allow_html=True
)


# Load job dataset
jobs = pd.read_csv("jobs.csv")

st.markdown("### 🛠️ Enter Your Skills")

user_skills = st.text_input(
    "Your Skills",
    placeholder="Example: Java, SQL, HTML, CSS"
)

if st.button("🔍 Recommend Jobs"):

    if not user_skills:
        st.warning("Please enter at least one skill.")

    else:
        # Convert user skills into a list
        skills = [
            skill.strip().lower()
            for skill in user_skills.split(",")
        ]

        results = []

        for _, job in jobs.iterrows():

            required_skills = [
                skill.strip().lower()
                for skill in job["required_skills"].split(",")
            ]

            matched_skills = set(skills) & set(required_skills)
            missing_skills = set(required_skills) - set(skills)

            match_percentage = (
                len(matched_skills) / len(required_skills)
            ) * 100
            # Explain why this job is recommended
            if matched_skills:
                explanation = (
                    f"You match {len(matched_skills)} out of "
                    f"{len(required_skills)} required skills: "
                    f"{', '.join(matched_skills)}."
                )
            else:
                explanation = (
                    "You currently do not match the required skills "
                    "for this job."
                )

            results.append({
                "Job": job["job_title"],
                "Match": round(match_percentage, 2),
                "Matched Skills": ", ".join(matched_skills),
                "Missing Skills": ", ".join(missing_skills),
                "Explanation": explanation
            })

        results_df = pd.DataFrame(results)

        results_df = results_df.sort_values(
            by="Match",
            ascending=False
        )

        st.markdown("## 🎯 Recommended Jobs")

        for _, result in results_df.head(5).iterrows():
            st.markdown('<div class="job-card">', unsafe_allow_html=True)


            st.write(f"### {result['Job']}")
            st.write(f"**Match: {result['Match']}%**")
            st.info(f"💡 Why recommended? {result['Explanation']}")

            st.write(
                f"✅ Matched Skills: "
                f"{result['Matched Skills'] or 'None'}"
            )

            st.write(
                f"❌ Skill Gap: "
                f"{result['Missing Skills'] or 'None'}"
            )
            st.markdown('</div' , unsafe_allow_html=True)
            st.divider() 