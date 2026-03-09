def render_overview(model, X):
    st.markdown("""
    ### 🔍 Model Pipeline Overview

    **Input**  
    - User behavior metrics  
    - Timing features  
    - Interaction patterns  

    **Model**  
    - Gradient-Boosted Trees  
    - Non-linear feature interactions  

    **Output**  
    - Probability of cheating  
    - Binary classification
    """)

    st.metric("Number of Features", X.shape[1])