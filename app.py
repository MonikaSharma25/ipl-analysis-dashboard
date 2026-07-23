import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st


data=pd.read_csv('matches.csv')
options=pd.concat([data['team1'],data['team2']]).unique()

st.title('real time analysis')
userteam1=st.sidebar.selectbox(label='choose team 1',options=options)
userteam2= st.sidebar.selectbox(label='choose team 2',options=options)


# venueop=data['venue'].unique()
# venue=st.sidebar.selectbox(label='select venue',options=venueop)

# op=['team1','team2']
# tosswinner=st.sidebar.radio(label='who won the toss',options=op)

if userteam1!=userteam2:
    reqdata=((data['team1']==userteam1) & (data['team2']==userteam2))| ((data['team2']==userteam1)& (data['team1']==userteam2))
    counts=reqdata.value_counts()
    value= counts.get(True,0)

    st.metric(label=f"total matches played between{userteam1} and {userteam2} are",value=value)
    dataplot=data[reqdata]
    tossdata=dataplot['toss_winner'].value_counts()
    val=str(tossdata.index[0])
    st.metric(label=f"most toss won were ",value=val)

# st.write(f"most number of toss winner was {}")



    winner=dataplot['winner'].value_counts()
    print(winner)
    fig,ax=plt.subplots(figsize=(2,2))
    ax.pie(winner,labels=winner.index
       ,autopct='% 1.1f%%'
       ,shadow = 0.6)


    st.write("Here's the chart" )

    st.pyplot(fig)

else:
    st.warning("select two different teams")



