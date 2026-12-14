import random
import streamlit as st

# Get registered members
members = members_df.copy()

# Each member gets two lottery chances
total_members = len(members)
chances_per_member = 2
total_numbers = total_members * chances_per_member

# Generate 82 unique lottery numbers
numbers = list(range(1, total_numbers + 1))
random.shuffle(numbers)

# Assign two lottery numbers to each member
members["Lottery_Number_1"] = numbers[:total_members]
members["Lottery_Number_2"] = numbers[total_members:]

# Display lottery results
st.success(
    f"Successfully generated {total_numbers} lottery numbers "
    f"for {total_members} members."
)

st.dataframe(members, use_container_width=True)
