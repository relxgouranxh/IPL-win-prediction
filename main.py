import streamlit as st
import pickle
import pandas as pd
pipe=pickle.load(open("pipe.pkl",'rb'))
st.title("IPL Win Prediction")
teams=['Sunrisers Hyderabad',
 'Mumbai Indians',
 'Royal Challengers Bangalore',
 'Kolkata Knight Riders',
 'Kings XI Punjab',
 'Chennai Super Kings',
 'Rajasthan Royals',
 'Delhi Capitals']

cites=['Chandigarh', 'Jaipur', 'Delhi', 'Kolkata', 'Mumbai',
       'East London', 'Chennai', 'Hyderabad', 'Ahmedabad', 'Bangalore',
       'Pune', 'Visakhapatnam', 'Sharjah', 'Mohali', 'Bengaluru',
       'Dharamsala', 'Centurion', 'Abu Dhabi', 'Ranchi', 'Bloemfontein',
       'Cuttack', 'Durban', 'Cape Town', 'Johannesburg', 'Indore',
       'Port Elizabeth', 'Raipur', 'Nagpur', 'Kimberley']
col1,col2=st.columns(2)
with col1:
    batting_team=st.selectbox("Select Batting team : ",sorted(teams))
with col2:
    bowling_team=st.selectbox("select bowling team : ",sorted(teams))
    
city=st.selectbox("Select Hosted city : ",cites)

target=st.number_input("Enter target ")

col3,col4,col5=st.columns(3)
with col3:
    score=st.number_input("score")
with col4:
    over=st.number_input("Over Completed")
with col5:
    wickets=st.number_input("wicket_out")

if st.button("Predict Probability"):
    run_left=target-score
    ball_left=120-(over*6)
    wicket=10-wickets
    crr=score/over
    rrr=(run_left*6)/ball_left

    df=pd.DataFrame({"batting_team":[batting_team],"city":[city],"bowling_team":[bowling_team],"Runs_left":[run_left],"balls_left":[ball_left],"wickets_left":wicket,"total_runs_x":[target],"crr":[crr],"rrr":[rrr]})


    result=pipe.predict_proba(df)
    loss=result[0][0]
    win=result[0][1]
    st.header(batting_team + "- "+str(round(win*100))+"%")
    st.header(bowling_team + "- "+str(round(loss*100))+"%")
