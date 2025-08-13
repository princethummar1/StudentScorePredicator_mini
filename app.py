import streamlit as st
import numpy as np 
import joblib 

model =  joblib.load('best_model.pkl')
st.title('Student  Exam Score Predictor')

study_hours = st.slider("Study Hour per Day" ,0.0 ,12.0,2.0)
attendance = st.slider('Attendance Percentage',0.0,100.0,80.0)
mental_health = st.slider('Mental Health Ratting (1-10)',1,10,5)
sleep_hours = st.slider('Sleep Hour per Night',0.0,12.0,7.0)
part_time_job =st.selectbox('Part-Time Job' ,['No','Yes'])

ptj_encoder = 1 if  part_time_job == 'Yes' else 0

if st.button('Predict Exam Score '):
    input_Data = np.array([[study_hours,attendance,mental_health,sleep_hours,ptj_encoder]])
    perdiction = model.predict(input_Data)[0]
    
    perdiction = max(0,min(100,perdiction))
    
    st.success(f'Predication  Exam Score : {perdiction:.2f}')