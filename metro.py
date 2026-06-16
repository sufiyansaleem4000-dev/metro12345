import streamlit as st
st.title("METRO + CAB BOOKING")
 # metro stations list 

stations = [
    "SELECT",
    "JNTUH",
    "MYP",
    "Ameerpet",
    "LBNagar"
]

from_station = st.selectbox("from station",stations)
to_station = st.selectbox("to station",stations)
tickets = st.number_input("Number of tickets",min_value=1,value =1)
need_cab = st.radio("do you need a cab?",["Yes","No"],index = None)
cab_destination = ""
cab_fare = 0
if need_cab == "Yes":
    cab_destination = st.text_input("Destination")
    cab_fare = 130

if st.button("Book"):
    if from_station == to_station:
        st.error('Both stations are same')
    if from_station == "SELECT":
        st.error("Select from_station")
        
    if to_station == "SELECT":
        st.error("Select To_station")
    else:
        metro_fare = 30 * tickets
        total = metro_fare + cab_fare
        st.success("Booking Done!")
        st.subheader("* BILL DETAILS * ")
        st.write(f"From station: {from_station}")
        st.write(f"To station: {to_station}")
        st.write(f"tickets: {tickets}")
        st.write(f"Metro Fare: {metro_fare}")
        if need_cab == "Yes":
            st.write(f"Cab From:{to_station}")
            st.write(f"To {cab_destination}")
            st.write(f"cab Bill:{cab_fare}")
            st.write(f"---Total bill: {total}")