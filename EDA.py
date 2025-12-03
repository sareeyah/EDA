import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import io

# ----- CUSTOM CSS (Do NOT modify your logic) -----
st.markdown("""
<style>

 /* Main background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to bottom right, #1e1e1e, #2c2c54);
}

 /* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #1b1b2f;
}

 /* Sidebar text */
[data-testid="stSidebar"] * {
    color: inherit !important;
}

 /* Header formatting */
h1 {
    font-weight: 700 !important;
}

 /* Section headers */
h2, h3, h4 {
    color: #00aaff !important;
    margin-top: 25px !important;
}

 /* Cards look for dataframe */
.stDataFrame {
    border: 1px solid #444;
    border-radius: 10px;
    padding: 10px;
    background-color: #ffffff10;
}

 /* Buttons */
.stButton>button {
    background-color: #007bff;
    color: white;
    border-radius: 8px;
    padding: 10px 20px;
    border: none;
    font-size: 16px;
}

.stButton>button:hover {
    background-color: #0056b3;
    color: inherit;
}

 /* Dropdown styling */
.stSelectbox, .stMultiSelect {
    color: black !important;
    background-color: inherit !important;
}

/* Metric cards */
[data-testid="metric-container"] {
   background-color: #ffffff15;
   border-radius: 12px;
   padding: 15px;
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<h1 style='text-align:center; color:#2c7be5; margin-bottom:0.2rem;'>
📊📈 Exploratory Data Analysis (EDA)
</h1>

<p style='text-align:center; color:white; font-size:17px;'>
📤Upload Your File To Begin Interactive Data Exploration
</p>
""", unsafe_allow_html=True)

st.write("---")

st.set_page_config(page_title="EDA",layout="wide",page_icon="🔎")


# uploading file
uploaded_file = st.file_uploader("📁Upload Your File",type=["csv","xlsx","xls","json"])

if uploaded_file is not None:

    try:
       file_extension = uploaded_file.name.split('.')[-1]

       if file_extension == "csv":
          df = pd.read_csv(uploaded_file)
          st.success("Your **CSV** File Uploaded Successfully")
       elif file_extension == "xlsx" or file_extension == "xls":
          df = pd.read_excel(uploaded_file)
          st.success("Your **Excel** File Uploaded Successfully")
       elif file_extension == "json":
          df = pd.read_json(uploaded_file)
          st.success("Your **Json** File Uploaded Successfully")

       bool_cols = df.select_dtypes(include=['bool']).columns
       df[bool_cols] = df[bool_cols].astype(str)
       
    except Exception as e:
      st.error("Unsupported file format. Please upload a valid file") 
      st.exception(e)
      st.stop()

    preview_rows = st.slider(
       "Select number of rows to preview",
       min_value=1,
       max_value=len(df),
       value=5
    )
    st.write("preview_rows:", preview_rows)

    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px; text-align:left'>
    👁️ Preview Of Data
    </h3>
    """, unsafe_allow_html=True)
    st.dataframe(df.head(preview_rows))

    # ---- DATA OVERVIEW SECTION ----
    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px;'>📌 Data Overview</h3>
    """, unsafe_allow_html=True)

# Create 4 columns for statistics
    c1, c2, c3, c4 = st.columns(4)

    card_style = """
    background-color:#2c7be5;
    padding:10px;
    border-radius:8px;
    text-align:center;
    border:1px solid #1b5bbf;
    width:100%;
    height:90px;
    display:flex;
    flex-direction:column;
    justify-content:center;
    """
    title_style = "color:white; font-size:13px; margin:0;"
    value_style = "font-size:20px; color:white; margin:0; font-weight:bold;"

    with c1:
       st.markdown(f"""
       <div style="{card_style}">
           <p style='{title_style}'>📏 Rows</p>
           <p style='{value_style}'>{df.shape[0]}</p>        
       </div>
       """, unsafe_allow_html=True)

    with c2:
       st.markdown(f"""
       <div style="{card_style}">
           <p style='{title_style}'>📐 Columns</p>
           <p style='{value_style}'>{df.shape[1]}</p>
       </div>
       """, unsafe_allow_html=True)

    with c3:
       st.markdown(f"""
       <div style="{card_style}">
           <p style='{title_style}'>⚠ Missing</p>
           <p style='{value_style}'>{df.isnull().sum().sum()}</p>
       </div>
       """, unsafe_allow_html=True)

    with c4:
       st.markdown(f"""
       <div style="{card_style}">
           <p style='{title_style}'>♻ Duplicates</p>
           <p style='{value_style}'>{df.duplicated().sum()}</p> 
       </div>
       """, unsafe_allow_html=True)


    # ---------------------------------------
# COMPLETE SUMMARY (df.info)
# ---------------------------------------

# Add clean spacing
    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px; text-align:left'>
    🧾 Complete Summary Of Dataset
    </h3>
    """, unsafe_allow_html=True)

    buffer = io.StringIO()
    df.info(buf=buffer)
    info = buffer.getvalue()
    st.text(info)

    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px; text-align:left'>
    🔠 Statistical Summary For Non-Numerical Features
    </h3>
    """, unsafe_allow_html=True)
    
    object_cols = df.select_dtypes(include='object')
    if object_cols.empty:
       st.info("No object (string) columns available.")
    else:
       st.dataframe(df.describe(include='object'))

    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px; text-align:left'>
    📋 Select Your Desired Columns
    </h3>
    """, unsafe_allow_html=True)  

    #st.write("**📋Select Your Desired Columns**")
    column = st.multiselect("Choose Columns",df.columns.tolist())

    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px; text-align:left'>
    👀 Preview
    </h3>
    """, unsafe_allow_html=True) 
    
    if column:
       st.dataframe(df[column].head())
    else:
       st.info("No Columns Selected. Showing Full Dataset")
       st.dataframe(df.head())

    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px; text-align:left'>
    📈 Data Visualization
    </h3>
    """, unsafe_allow_html=True)  
    
    # CHART TYPES
    chart_type = st.selectbox("Select a chart type",[
       "Line Chart",
       "Bar Chart",
       "Pie Chart",
       "Histogram",
       "Count Plot",
       "Boxplot",
       "Scatter Plot",
       "Correlation Heatmap"
  
    ])

    # Numeric and categorical columns
    # List to feed into the dropdown
    num_cols = df.select_dtypes(include=['int','float']).columns
    cat_cols = df.select_dtypes(include=['object','category']).columns

      # PIE CHART
    if chart_type == "Pie Chart":
       if len(cat_cols) == 0:
          st.info("No categorical columns available for Pie Chart")
       else:
          col = st.selectbox("Choose a column",cat_cols)  # Categorical only

      # HISTOGRAM
    elif chart_type == "Histogram":
       col = st.selectbox("Choose column",num_cols)  # Numeric only

      # COUNT PLOT
    elif chart_type == "Count Plot":
       col = st.selectbox("Choose column",cat_cols) # Categorical only

      # LINE CHART
    elif chart_type in ["Line Chart"]:
       x_col = st.selectbox("X-axis(*Line chart work best with numeric or time-based data*)",df.select_dtypes(include=['int','float','datetime64']).columns)  
       y_col = st.selectbox("Y-axis",num_cols)    # y --> Numeric

      # BAR CHART & BOX PLOT
    elif chart_type in ["Bar Chart","Boxplot"]:
       x_col = st.selectbox("X-axis",cat_cols)   # x --> Categorical
       y_col = st.selectbox("Y-axis",num_cols)   # y --> Numerical

      # SCATTER PLOT
    elif chart_type == "Scatter Plot":
       x_col = st.selectbox("X-axis",num_cols)   # x and y --> Numeric
       y_col = st.selectbox("Y-axis",num_cols)

      # CORRELATION HEATMAP
    elif chart_type == "Correlation Heatmap":
       
       # check for numeric columns
       if len(num_cols) == 0:
          st.info("No numeric columns available for correlation heatmap.")

if uploaded_file is not None:
   generate = st.button("Generate Graph")

   if generate:
      if chart_type == "Pie Chart":
         fig,ax = plt.subplots(figsize=(7,7))
         pie_data = df[col].value_counts()
         ax.pie(
         pie_data,
         labels=pie_data.index,
         autopct='%1.1f%%',
         startangle=90
         )
         ax.set_title(f"Distribution of {col}")
         st.pyplot(fig)
       
      elif chart_type == "Histogram":
         fig,ax = plt.subplots(figsize=(10,5))
         sns.histplot(df[col],kde=True, ax=ax)
         ax.set_title(f"Histogram of {col}")
         st.pyplot(fig)

      elif chart_type == "Count Plot":
         fig,ax = plt.subplots(figsize=(10,5))
         sns.countplot(data=df, x=col, ax=ax)
         ax.set_title(f"Count Plot for {col}")
         plt.xticks(rotation=45)
         st.pyplot(fig)

      elif chart_type == "Line Chart":
         fig,ax = plt.subplots(figsize=(10,5))
         sns.lineplot(data=df, x=x_col, y=y_col, ax=ax)
         plt.title(f"{y_col} vs {x_col}")
         st.pyplot(fig)

      elif chart_type == "Bar Chart":
         fig,ax = plt.subplots(figsize=(10,5))  # creates an isolated figure. avoids streamlit warning
         sns.barplot(data=df, x=x_col, y=y_col, ax=ax) # tells seaborn to draw the bar chart inside that figure
         ax.set_title(f"{y_col} by {x_col}")  
         plt.xticks(rotation=45)  # makes long category label readable
         st.pyplot(fig)

      elif chart_type == "Boxplot":
         fig,ax = plt.subplots(figsize=(10,5))  # creates an isolated figure. avoids streamlit warning
         sns.boxplot(data=df, x=x_col, y=y_col, ax=ax) # x_col : creates groups on the x axis
         ax.set_title(f"Boxplot of {y_col} by {x_col}")  # y_col = numeric (variable whose distribution we want to compare)
         plt.xticks(rotation=45)  # makes long category label readable
         st.pyplot(fig)

      elif chart_type == "Scatter Plot":
         fig,ax = plt.subplots(figsize=(10,5))
         sns.scatterplot(data=df,x=x_col, y=y_col, ax=ax)
         ax.set_title(f"Scatter Plot: {y_col} vs {x_col}")
         st.pyplot(fig)

      elif chart_type == "Correlation Heatmap":
         fig,ax = plt.subplots(figsize=(10,6))
         corr = df[num_cols].corr()
         sns.heatmap(
            corr,
            annot=True, 
            cmap="coolwarm",
            linewidths=0.5,
            ax=ax
            )
         ax.set_title("Correlation Heatmap")
         st.pyplot(fig)


      

if uploaded_file is not None:

    

    st.markdown("""
    <h3 style='color:#2c7be5; margin-top:30px; text-align:left'>
    ❓Statistical Query
    </h3>
    """, unsafe_allow_html=True)
    
    query = st.selectbox(
        "**Choose a query:**",
        ["mean", "median", "mode", "missing"]
    )
    query = query.lower()

    # Missing
    if query == "missing":
        missing_df = pd.DataFrame({
           "Missing Count": df.isnull().sum(),
           "Missing %": (df.isnull().mean() * 100).round(2)
           })
        st.dataframe(missing_df)
        
    # Mean
    elif query == "mean":
        num_cols = df.select_dtypes(include=['number']).columns
        col = st.selectbox("Choose a numeric column", num_cols)
        st.write(f"Mean of {col}: {df[col].mean():.2f}")

    # Median
    elif query == "median":
        num_cols = df.select_dtypes(include=['number']).columns
        col = st.selectbox("Choose a numeric column", num_cols)
        st.write(f"Median of {col}: {df[col].median():.2f}")

    # Mode
    elif query == "mode":
        col = st.selectbox("Choose a column", df.columns)
        st.write(f"Mode of {col}: {df[col].mode()[0]}")

else:
    st.info("Please upload a file to begin.")

   



















  
      
     



    

 

    

       
 
       












    

    








    
    



        











    
    



        








