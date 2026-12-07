# GenAI – Streamlit Practice Projects

A collection of beginner-level Python applications developed using Streamlit as part of GenAI training.


## Technologies Used

- Python
- Streamlit
- Visual Studio Code


### 3. Install Dependencies

```bash
pip install streamlit
```

## Running the Applications

Run each application separately using the following commands.

**Basic Application**
```bash
streamlit run app_basic.py
```

**Price Calculator**
```bash
streamlit run app_discount.py
```

**Product Form**
```bash
streamlit run app_product_form.py
```

**Sales Dashboard**
```bash
streamlit run app_dashboard.py
```

## Application Features

### 1. Price Calculator
- Accepts product price as input.
- Provides a discount slider ranging from 0% to 50%.
- Calculates the final discounted price.
- Displays results using Streamlit success messages.
- Shows before-and-after price comparison.

### 2. Product Form
- Accepts product name.
- Provides category selection.
- Accepts product price.
- Uses a sidebar form interface.
- Displays product details after submission.

### 3. Sales Dashboard
- Allows users to select a month.
- Stores monthly sales in a Python dictionary.
- Displays selected month's sales using `st.metric()`.
- Visualizes monthly sales using `st.bar_chart()`.

## Streamlit Concepts Practiced

- `st.title()`
- `st.write()`
- `st.text_input()`
- `st.number_input()`
- `st.selectbox()`
- `st.slider()`
- `st.button()`
- `st.success()`
- `st.metric()`
- `st.columns()`
- `st.bar_chart()`
- `st.sidebar`

## Learning Objectives

- Understand Streamlit fundamentals.
- Handle user inputs and selections.
- Perform calculations using Python.
- Display dynamic results.
- Build interactive dashboards.
- Visualize data using Streamlit components.

## Author

**Chitransh Singh**

Project: GenAI – Streamlit Practice  
Language: Python