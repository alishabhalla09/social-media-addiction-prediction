import streamlit as st
import pickle

st.title("Addiction_prediction")

st.set_page_config(page_title="Addiction_prediction", page_icon=":smiley:", layout="wide")


def load_model():
    return pickle.load(open('ab_model.pkl', 'rb'))

model=load_model()

value_1=st.number_input("Avg_Daily_Usage_Hours: ")
st.write("Value Entred: ",value_1)

value_2=st.selectbox('Affects_Academic_Performance',[0,1])
st.write("Value Entred: ",value_2)

value_3=st.number_input('Sleep_Hours_Per_Night')
st.write("Value Entred: ",value_3)

value_4=st.number_input('Mental_Health_Score',[4,5,6,7,8,9])
st.write("Value Entred: ",value_4)

value_5=st.number_input('Conflicts_Over_Social_Media',[0,1,2,3,4,5])
st.write('Value Entred: ',value_5)

if st.button('predict'):
    input_data=[[value_1,value_2,value_3,value_4,value_5]]
    prediction=model.predict(input_data)
    st.write("Prediction:",prediction[0])