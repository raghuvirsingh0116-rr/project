import streamlit as st
import seaborn as sns
import matplotlib.pyplot as pl
from streamlit_option_menu import option_menu
import plotly.express as px       
import pandas as pd

df=pd.read_csv("raghu.csv")
df.info()
df1=pd.read_csv("d2.csv")
df.info()
st.set_page_config(page_title="apna kmm ", page_icon="in", layout="wide")

with st.sidebar:
    opt=option_menu("Main Menu", ["Home","Dataset","Processing","Visualization","About"],icons=["house","table","gear","bar-chart","person"],menu_icon="cast",default_index=0)

if opt=="Home":

    st.title("Indian Tourism Trend Analysis")
    st.markdown("""
                ### Explore Tourism Trends Accross India
                This dashboard provides insights into tourism patterns using interactive visualizations and data analysis.

                #### Features:
                - 📈 Tourist arrival trends
                - 🗺️ State-wise tourism analysis
                - 🌍 Domestic vs Foreign tourists
                - 📊 Interactive charts
                - 📅 Year-wise comparisons
                 """) 
            
    st.image("im.jpg",use_container_width=True)
    st.header("About the Project")
    st.write("""
                 The Indian Tourism Trend Analysis Dashboard helps users understand
                 tourism growth, visitor statistics, and regional trends using data visualization.
                 """)

    col1, col2, col3 = st.columns(3)

    with col1:
     st.metric("States Covered", "33")

    with col2:
     st.metric("Years of Data", "2019-2021")

    with col3:
     st.metric("Tourism Categories", "Domestic & Foreign")

    st.info("👈 Use the sidebar to navigate through different analyses.")

elif opt=="Dataset":
    st.title("Dataset")
    t1,t2,t3=st.tabs(["Data","Columns","Summary"])

    with t1:
        st.title("FIRST DATASET")
        st.dataframe(df)
        
        st.title("SECOND DATASET")
        st.dataframe(df1)
    with t2:
        st.title("FIRST DATASET")
        st.write(df.columns)
        
        st.title("SECOND DATASET")
        st.write(df1.columns)

    with t3:
        st.title("FIRST DATASET")
        st.write(df.describe())
        
        st.title("SECOND DATASET")
        st.write(df1.describe())
elif opt=="Processing":
    st.title("Processing")
    t1,t2=st.tabs(["Before-Processing","After-Processing"])

    with t1:
        st.title("FIRST DATASET")
        st.write(df.isna().sum())
        
        st.title("SECOND DATASET")
        st.write(df1.isna().sum())

    with t2:
        st.title("FIRST DATASET")
        df.drop(columns=["unnamed:_0","weekly_off"],inplace=True)
        df.dropna(inplace=True)
        df.reset_index(drop=True,inplace=True)
        st.write(df.isna().sum())
        
        st.title("SECOND DATASET")
        df1.dropna(inplace=True)
        df1.reset_index(drop=True,inplace=True)
        st.write(df1.isna().sum())

elif opt=="Visualization":
    st.title("Visualization")
    df.drop(columns=["unnamed:_0","weekly_off"],inplace=True)
    df.dropna(inplace=True)
    df.reset_index(drop=True,inplace=True)
    
    df1.dropna(inplace=True)
    df1.reset_index(drop=True,inplace=True)
        


    t1,t2,t3=st.tabs(["Streamlit","Plotly","Seaborn"])

    with t1:
        st.title("FIRST DATASET")
        st.bar_chart(df,x="type",y="google_review_rating",color="city",x_label="CONTINENT",y_label="RATINGS")

        st.area_chart(df,x="state",y="time_needed_to_visit_in_hrs")
        
        st.scatter_chart(df,x="state",y="time_needed_to_visit_in_hrs",color="city",x_label="STATE",y_label="TIME TO VISIT(HOUR)",size="entrance_fee_in_inr")

        st.bar_chart(df1,x="Name of the Monument ",y="Domestic-2019-20",x_label="CONTINENT",y_label="RATINGS") 


#with t2:
        #bar
        # fig1=px.bar(df,x="Continent",y="TotalCases")
        # st.plotly_chart(fig1)

        # fig12=px.bar(df,x="Continent",y="TotalCases",color="Country/Region",title="Total case by continent",hover_data=["Population","TotalRecovered"])
        # st.plotly_chart(fig12)

        # #line
        #fig2=px.line(df,x="TotalDeaths",y="TotalCases")
        #st.plotly_chart(fig2)

        # fig21=px.line(df,x="TotalDeaths",y="TotalCases",title="Total case by continent",hover_data=["Population","TotalRecovered"],line_dash="Continent")
        # st.plotly_chart(fig21)
        # fig22=px.line(df,x="TotalDeaths",y="TotalCases",color="Continent",title="Total case by continent",hover_data=["Population","TotalRecovered"])
        # st.plotly_chart(fig22)
        # fig23=px.line(df,x="TotalDeaths",y="TotalCases",color="Continent",title="Total case by continent",hover_data=["Population","TotalRecovered"],log_x=True,log_y=True)
        # st.plotly_chart(fig23)

        #area
        # fig3=px.area(df,x="Population",y="TotalCases")
        # st.plotly_chart(fig3)

        # fig31=px.area(df,x="Population",y="TotalCases",title="Total case by continent",hover_data=["Population","TotalRecovered"],color="Continent")
        # st.plotly_chart(fig31)

        # #scatter
        #fig4=px.scatter(df,x="TotalDeaths",y="TotalCases")
        #st.plotly_chart(fig4)

        # fig41=px.scatter(df,x="TotalDeaths",y="TotalCases",title="Total case by continent",hover_data=["Population","TotalRecovered"],color="Continent")
        # st.plotly_chart(fig41)

        # fig42=px.scatter(df,x="TotalDeaths",y="TotalCases",color="Continent",title="Total case by continent",hover_data=["Population","TotalRecovered"],size="TotalRecovered",size_max=50)
        # st.plotly_chart(fig42)

        # fig43=px.scatter(df,x="TotalDeaths",y="TotalCases",color="Continent",title="Total case by continent",hover_data=["Population","TotalRecovered"],size="TotalRecovered",size_max=50,log_x=True,log_y=True)
        # st.plotly_chart(fig43)

        #3-d
        # fig5=px.scatter_3d(df,x="TotalDeaths",y="TotalCases",z="TotalRecovered",color="Continent",log_x=True,log_y=True,log_z=True,title="Total case by continent",size="TotalRecovered",size_max=50)
        # st.plotly_chart(fig5)

        #pie
        #fig6=px.pie(df,names="Continent",values="TotalCases",title="Total case by continent")
        #st.plotly_chart(fig6)

        # fig61=px.pie(df,names="Continent",values="TotalCases",title="Total case by continent",hole=0.5)
        # st.plotly_chart(fig61)

        #Sunburst
        #fig7=px.sunburst(df,path=["Continent","Country/Region","Population"],values="TotalCases",title="Total case by continent")
        #st.plotly_chart(fig7)

