import streamlit as st
from optimizer import activities, optimize_trip

st.title("Trip Budget Optimizer")

budget = st.number_input("Enter your total budget:", min_value=0, value=2000, step=100)

if st.button("Optimize Itinerary"):
    chosen, total_score, total_cost = optimize_trip(budget, activities)
    
    st.subheader(f"Total Enjoyment: {total_score} | Total Cost: {total_cost}")
    for item in chosen:
        st.write(f"- **{item['name']}** — Cost: {item['cost']} (Score: {item['score']}/10)")