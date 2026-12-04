# app.py
# Author: Michael Daly

import streamlit as st

from agent import SupportChatbot
from database import (
    all_jobs,
    approve_request,
    create_tables,
    job_ids,
    jobs_by_status,
    reject_request,
    set_contract_total,
    waiting_requests,
)
from fallback_model import FallbackModel
from keyword_model import KeywordModel
from ollama_model import OllamaModel
from settings import DB_FILE, INSTRUCTIONS, MODEL_NAME
from tools import InvoiceTools

COURSE_MODEL = "Course model, keyword rules if it is down"
KEYWORDS_ONLY = "Keyword rules only (no AI)"


def make_model(choice):
    """Return the model selected in the sidebar."""
    if choice == KEYWORDS_ONLY:
        return KeywordModel()
    return FallbackModel(OllamaModel(MODEL_NAME), KeywordModel())


def show(text):
    """Display text without interpreting dollar signs as math."""
    st.markdown(text.replace("$", "\\$"))


create_tables(DB_FILE)

st.title("Order Invoice Assistant")

choice = st.sidebar.radio(
    "Model",
    [COURSE_MODEL, KEYWORDS_ONLY],
)

st.sidebar.caption(
    "If Ollama is not running, the keyword rules answer instead. "
    "They can look up jobs and invoice information but cannot "
    "file a contract total correction request."
)


if "bot" not in st.session_state:
    tools = InvoiceTools(DB_FILE)
    st.session_state.bot = SupportChatbot(
        "Wonder",
        INSTRUCTIONS,
        tools,
        KeywordModel(),
    )

bot = st.session_state.bot
bot.model = make_model(choice)


chat_tab, staff_tab = st.tabs(["Chat", "Staff"])


with chat_tab:
    for message in bot.history:
        if message["role"] != "tool":
            with st.chat_message(message["role"]):
                show(message["content"])

    user_message = st.chat_input(
        "Ask Wonder about a job, invoice, or contract total correction"
    )

    if user_message:
        with st.spinner("Wonder is thinking..."):
            bot.respond(user_message)

        st.rerun()

with staff_tab:
    if "notice" in st.session_state:
        st.success(st.session_state.notice)
        del st.session_state.notice

    if "error_notice" in st.session_state:
        st.error(st.session_state.error_notice)
        del st.session_state.error_notice

    st.subheader("Waiting for approval")

    waiting = waiting_requests(DB_FILE)

    if waiting == []:
        st.write("Nothing is waiting.")

    for request in waiting:
        number = request["number"]
        job_id = request["job_id"]
        new_total = int(request["new_value"]) / 100

        text_col, approve_col, reject_col = st.columns([4, 1, 1])

        text_col.text(
            f"Request {number}: Correct job {job_id} "
            f"contract total to ${new_total:,.2f}"
        )

        if approve_col.button("Approve", key=f"approve{number}"):
            if approve_request(DB_FILE, number):
                st.session_state.notice = f"Request {number} approved."
            else:
                st.session_state.error_notice = (
                    f"Request {number} could not be approved."
                )
            st.rerun()

        if reject_col.button("Reject", key=f"reject{number}"):
            if reject_request(DB_FILE, number):
                st.session_state.notice = f"Request {number} rejected."
            else:
                st.session_state.error_notice = (
                    f"Request {number} could not be rejected."
                )
            st.rerun()

    st.subheader("Construction job records")
    st.dataframe(all_jobs(DB_FILE))

    st.subheader("Jobs by status")
    st.dataframe(jobs_by_status(DB_FILE))

    st.subheader("Correct recorded contract total")

    with st.form("contract_correction"):
        job_id = st.selectbox("Job ID", job_ids(DB_FILE))

        amount = st.number_input(
            "New recorded contract total ($)",
            min_value=0.0,
            step=0.01,
            format="%.2f",
        )

        if st.form_submit_button("Save correction"):
            total_cents = round(amount * 100)

            set_contract_total(
                DB_FILE,
                job_id,
                total_cents,
            )

            st.session_state.notice = (
                f"Job {job_id} recorded contract total updated to ${amount:,.2f}."
            )

            st.rerun()
