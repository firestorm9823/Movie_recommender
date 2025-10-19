import streamlit as st
import pickle
import pandas as pd

movie_dict=pickle.load(open('movie_dict.pkl','rb'))
movies=pd.DataFrame(movie_dict)

st.title('Movie Recommmend')

selected_movie_name = st.selectbox(
    'How You Like ',
    movies['title'].values

)

if st.button('Recommend'):
    recommend(selected_movie_name)
    st.write(selected_movie_name)