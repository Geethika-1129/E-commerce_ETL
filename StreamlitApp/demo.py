import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px 


fig, ax = plt.subplots()

st.title("Hello, Streamlit !")
st.write(":100: This is your first streamlit app")
st.text("Lets get started")

name = st.text_input("Enter your name:")
if st.button("Submit"):
    st.success(f"Hello, {name}!")

df = pd.DataFrame(np.random.randn(5,2), columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)
st.area_chart(df)

st.sidebar.title("Navigation")
st.image("https://thumbs.dreamstime.com/b/beautiful-rain-forest-ang-ka-nature-trail-doi-inthanon-national-park-thailand-36703721.jpg",caption="Sample Image" )
st.video("https://youtu.be/XfxqOhAL8NI")

upload_file = st.sidebar.file_uploader("upload a csv", type='csv')
if upload_file:
    df = pd.read_csv(upload_file)
    st.dataframe(df)

st.title("Text and Markdown Demo")
st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("**Bold**, *Italic* ,Code, [Link](https://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")

st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("pick a number", min_value=0,max_value=100)
st.slider("Choose a range", 0, 100)
st.selectbox("Select a fruit",["Apple","Orange","grapes","banana","mango"])
st.multiselect("Choose toopings",["Cheese","Tomato","Onion","Brinjal"])
st.radio("pick one",["Option A","Option B","Option C"])
st.checkbox("I agree to the terms")

if st.button("Click me"):
    st.success("Button Clicked!")

if st.checkbox("Show Details"):
    st.info("Here are more details...")

option = st.radio("Choose view", ["Show Chart", "Show table"])
if option == "Show Chart":
    st.write("Chart Would appear here")
else:
    st.write("Table would apper here")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")
    if submitted:
        st.success(f"Welcome, {username}!")

col1,col2 = st.columns(2)
with col1:
    st.button("Press me in Column 1")
with col2:
    st.button("press me in Column 2")

audio_file = open(r"C:\Users\GEETHIKA\Downloads\Pasi-Chilaka-Telugu-Love-Song-Flute-Music-Ringtone (1).mp3", "rb")
st.audio(audio_file.read(), format="audio/mp3")

fig,ax = plt.subplots()
ax.plot([1,2,3], [1,4,9])
st.pyplot(fig)

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y = "sepal_length")
st.plotly_chart(fig)