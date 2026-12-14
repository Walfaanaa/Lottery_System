
import streamlit as st
import pandas as pd
import random
import os
from datetime import datetime

# =========================
# CONFIGURATION
# =========================

st.set_page_config(
    page_title="EGSA Lottery System",
    page_icon="🎟️",
    layout="wide"
)

PASSWORD_ASSIGN = "EGSA_ASSIGN_2026"
PASSWORD_DRAW = "EGSA_DRAW_2026"
PASSWORD_RESET = "EGSA_RESET_2026"

ASSIGNMENT_FILE = "lottery_assignment.csv"
HISTORY_FILE = "lottery_history.csv"

CHANCES_PER_MEMBER = 2

# =========================
# REGISTERED MEMBERS
# =========================

MEMBER_IDS = [
    1001, 1002, 1003, 1004, 1005,
    1006, 1007, 1008, 1009, 1010,
    1011, 1012, 1013, 1014, 1015,
    1016, 1017, 1018, 1019, 1020,
    1022, 1023, 1024, 1025, 1026,
    1027, 1028, 1029, 1030, 1031,
    1032, 1033, 1034, 1035, 1036,
    1037, 1038, 1039, 1040, 1041
]

TOTAL_MEMBERS = len(MEMBER_IDS)
TOTAL_NUMBERS = TOTAL_MEMBERS * CHANCES_PER_MEMBER

# =========================
# INITIALIZE FILES
# =========================

def initialize_files():

    if not os.path.exists(ASSIGNMENT_FILE):
        pd.DataFrame(columns=[
            "Member ID",
            "Lottery Number 1",
            "Lottery Number 2"
        ]).to_csv(ASSIGNMENT_FILE, index=False)

    if not os.path.exists(HISTORY_FILE):
        pd.DataFrame(columns=[
            "Round",
            "Draw Date",
            "Winning Number",
            "Member ID"
        ]).to_csv(HISTORY_FILE, index=False)


def load_assignment():

    df = pd.read_csv(ASSIGNMENT_FILE)

    expected_columns = [
        "Member ID",
        "Lottery Number 1",
        "Lottery Number 2"
    ]

    if not all(col in df.columns for col in expected_columns):
        return pd.DataFrame(columns=expected_columns)

    return df[expected_columns]


def load_history():

    columns = [
        "Round",
        "Draw Date",
        "Winning Number",
        "Member ID"
    ]

    df = pd.read_csv(HISTORY_FILE)

    for col in columns:
        if col not in df.columns:
            df[col] = None

    return df[columns]


# =========================
# VALIDATE ASSIGNMENT
# =========================

def valid_assignment(df):

    if len(df) != TOTAL_MEMBERS:
        return False

    try:
        if df["Member ID"].astype(int).tolist() != MEMBER_IDS:
            return False

        number1 = pd.to_numeric(
            df["Lottery Number 1"], errors="coerce"
        )

        number2 = pd.to_numeric(
            df["Lottery Number 2"], errors="coerce"
        )

        all_numbers = number1.tolist() + number2.tolist()

        if pd.isna(all_numbers).any():
            return False

        if len(set(all_numbers)) != TOTAL_NUMBERS:
            return False

        if set(all_numbers) != set(range(1, TOTAL_NUMBERS + 1)):
            return False

        return True

    except Exception:
        return False


initialize_files()

# =========================
# TITLE
# =========================

st.title("🎟️ EGSA Lottery System")

st.markdown(
    f"""
    **Registered Members:** {TOTAL_MEMBERS}  
    **Chances per Member:** {CHANCES_PER_MEMBER}  
    **Total Lottery Numbers:** {TOTAL_NUMBERS}
    """
)

tab1, tab2, tab3 = st.tabs([
    "Assign Numbers",
    "Draw Lottery",
    "Round Control"
])

# ==========================================================
# TAB 1: ASSIGN LOTTERY NUMBERS
# ==========================================================

with tab1:

    st.subheader("🎟️ Assign Lottery Numbers")

    assign_pass = st.text_input(
        "Enter Assign Password",
        type="password",
        key="assign_password"
    )

    if assign_pass == PASSWORD_ASSIGN:

        df = load_assignment()

        if valid_assignment(df):

            st.success(
                f"Lottery numbers already assigned to "
                f"{TOTAL_MEMBERS} members."
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.info("Each member has exactly two unique lottery chances.")

        else:

            if not df.empty:
                st.warning(
                    "Existing lottery assignment is incomplete or invalid. "
                    "Generate a new assignment to replace it."
                )

            st.write(
                f"Generate {TOTAL_NUMBERS} unique numbers "
                f"for {TOTAL_MEMBERS} registered members."
            )

            if st.button(
                "Generate Lottery Numbers",
                type="primary",
                use_container_width=True
            ):

                # Generate exactly 82 unique numbers
                numbers = random.sample(
                    range(1, TOTAL_NUMBERS + 1),
                    TOTAL_NUMBERS
                )

                data = []

                for i, member_id in enumerate(MEMBER_IDS):

                    data.append({
                        "Member ID": member_id,
                        "Lottery Number 1": numbers[i],
                        "Lottery Number 2": numbers[
                            TOTAL_MEMBERS + i
                        ]
                    })

                result_df = pd.DataFrame(data)

                # Save assignment
                result_df.to_csv(
                    ASSIGNMENT_FILE,
                    index=False
                )

                st.success(
                    f"Successfully assigned {TOTAL_NUMBERS} "
                    f"unique lottery numbers to {TOTAL_MEMBERS} members!"
                )

                st.dataframe(
                    result_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    "Download Lottery Assignment",
                    data=result_df.to_csv(index=False),
                    file_name="EGSA_Lottery_Assignment.csv",
                    mime="text/csv"
                )

    elif assign_pass:
        st.error("Incorrect Assign Password.")

# ==========================================================
# TAB 2: DRAW LOTTERY
# ==========================================================

with tab2:

    st.subheader("🎯 Draw Lottery Winner")

    draw_pass = st.text_input(
        "Enter Draw Password",
        type="password",
        key="draw_password"
    )

    if draw_pass == PASSWORD_DRAW:

        df = load_assignment()
        history_df = load_history()

        if not valid_assignment(df):

            st.error(
                "Lottery assignment is missing or invalid. "
                "Please generate valid lottery numbers first."
            )

        else:

            st.success(
                f"Ready to draw from {TOTAL_NUMBERS} lottery chances."
            )

            if st.button(
                "🎯 DRAW WINNER",
                type="primary",
                use_container_width=True
            ):

                # Get all assigned lottery numbers
                assigned_numbers = (
                    df["Lottery Number 1"].tolist()
                    + df["Lottery Number 2"].tolist()
                )

                # Select one of the actual assigned numbers
                winning_number = random.choice(
                    assigned_numbers
                )

                # Identify the member holding the winning number
                winner = df[
                    (df["Lottery Number 1"] == winning_number) |
                    (df["Lottery Number 2"] == winning_number)
                ]

                if winner.empty:

                    st.error("No matching winner found.")

                else:

                    member_id = int(
                        winner.iloc[0]["Member ID"]
                    )

                    # Calculate round number
                    if history_df.empty:
                        round_no = 1
                    else:
                        history_df["Round"] = pd.to_numeric(
                            history_df["Round"],
                            errors="coerce"
                        )

                        round_no = int(
                            history_df["Round"].max()
                        ) + 1

                    # Record winner
                    new_row = pd.DataFrame([{
                        "Round": round_no,
                        "Draw Date": datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        ),
                        "Winning Number": winning_number,
                        "Member ID": member_id
                    }])

                    history_df = pd.concat(
                        [history_df, new_row],
                        ignore_index=True
                    )

                    history_df.to_csv(
                        HISTORY_FILE,
                        index=False
                    )

                    st.balloons()

                    st.success("🎉 CONGRATULATIONS! WINNER SELECTED")

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Round", round_no)
                    col2.metric("Winning Number", winning_number)
                    col3.metric("Winning Member ID", member_id)

                    st.subheader("Winner Details")

                    st.dataframe(
                        winner,
                        use_container_width=True,
                        hide_index=True
                    )

    elif draw_pass:
        st.error("Incorrect Draw Password.")

    # Display draw history
    st.divider()
    st.subheader("📜 Lottery Draw History")

    history_df = load_history()

    if not history_df.empty:

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Draw History",
            data=history_df.to_csv(index=False),
            file_name="EGSA_Lottery_History.csv",
            mime="text/csv"
        )

    else:
        st.info("No lottery draw history available yet.")

# ==========================================================
# TAB 3: ROUND CONTROL
# ==========================================================

with tab3:

    st.subheader("🔄 Round Control")

    reset_pass = st.text_input(
        "Enter Reset Password",
        type="password",
        key="reset_password"
    )

    if reset_pass == PASSWORD_RESET:

        st.warning(
            "Starting a new round clears the current number "
            "assignments but preserves previous draw history."
        )

        if st.button(
            "Start New Round",
            type="primary",
            use_container_width=True
        ):

            empty_df = pd.DataFrame(columns=[
                "Member ID",
                "Lottery Number 1",
                "Lottery Number 2"
            ])

            empty_df.to_csv(
                ASSIGNMENT_FILE,
                index=False
            )

            st.success(
                "New round started successfully!"
            )

            st.info(
                "Previous draw history has been preserved. "
                "Generate new lottery numbers for the next round."
            )

    elif reset_pass:
        st.error("Incorrect Reset Password.")

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "EGSA Lottery System | Two Chances Per Member | "
    "Unique Lottery Number Allocation"
)
