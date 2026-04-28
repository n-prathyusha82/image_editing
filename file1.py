import streamlit as st 
import cv2

st.title("Machine Learning")
st.write("Hello World")
st.write("Deep Learning")
st.write("Gen AI")
st.write("Python")
# a = st.number_input("Enter a number")
img = cv2.imread("butterfly.jpg")
st.image(img)
st.write("Resize it")
Height = st.slider("select the Height", 100,500)
Weidth = st.slider("select the weidth", 100,500)
img1 = cv2.resize(img,(Height,Weidth))
# st.text(a)
st.image(img1)