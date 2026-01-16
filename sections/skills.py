import streamlit as st

def show_skills():
    st.subheader("Technical Skills")
    st.write(
        """
    - 👨‍💻 **Languages & Querying:** Python, Scala, PySpark, SQL  
    - ⚙️ **Big Data & Orchestration:** Apache Spark, Apache Kafka, Apache Hive, Apache Airflow, Databricks  
    - 📊 **ML & Data Science:** Predictive Modelling, Feature Engineering, MLflow, Vertex AI  
    - 🗄️ **Databases:** BigQuery, MySQL (Stored Procedures), Cassandra (NoSQL), Oracle  
    - ☁️ **Cloud (Google Cloud Platform):** Dataproc, Composer, Cloud SQL, Cloud Storage, BigQuery  
    - 🧰 **Version Control & DevOps:** Git, Bitbucket, Jenkins  
    """
    )
    st.markdown("---")