import random
import streamlit as st

# Use your existing registered members DataFrame
total_members = len(members)

if total_members == 0:
    st.error("No registered members found.")
    st.stop()

# Generate two unique lottery chances per member
total_numbers = total_members * 2
numbers = random.sample(range(1, total_numbers + 1), total_numbers)

members["Lottery_Number_1"] = numbers[:total_members]
members["Lottery_Number_2"] = numbers[total_members:]

st.success(
    f"Generated {total_numbers} lottery chances for {total_members} members."
)

st.dataframe(members, use_container_width=True)
