# ==============================================================================
# 0. REQUIRED LIBRARIES & DEPENDENCIES
# ==============================================================================
# Core web framework for session state management and UI notifications
import streamlit as st


# ==============================================================================
# 1. SESSION STATE INITIALIZATION
# ==============================================================================
# Initialize required Streamlit session state keys to prevent KeyError exceptions
def init_state():
    """
    Initializes the Session State variables if they do not exist.
    This ensures the app has a stable state structure across re-runs.
    """
    # Initialize chat history list
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Initialize LLM object placeholder
    if "llm" not in st.session_state:
        st.session_state.llm = None

    # Initialize SQL database toolkit placeholder
    if "toolkit" not in st.session_state:
        st.session_state.toolkit = None


# ==============================================================================
# 2. STATE RESET & CALLBACK HANDLERS
# ==============================================================================
# Perform a hard reset on all session components when the API key is modified
def change_on_api_key():
    """
    Triggered when the user modifies the API Key.
    Performs a 'Hard Reset' to ensure the new key is used for future connections.
    """
    # Clear chat history to avoid context mismatch
    st.session_state.messages = []

    # Reset LLM and database toolkit to force re-initialization
    st.session_state.llm = None
    st.session_state.toolkit = None

    # Remove active agent executor so it rebuilds with the new key
    st.session_state.pop("agent_executor", None)

    st.toast("API Key updated! System reset.", icon="🔄")


# Perform a full system reset by wiping chat history, LLM, toolkit, and agent
def reset_state():
    """
    Triggered by the 'Full System Reset' button.
    Performs a 'Hard Reset': wipes chat history, resets the LLM,
    disconnects the database toolkit, and removes the active agent.
    """
    # Clear displayed chat history
    st.session_state.messages = []

    # Reset LLM and database toolkit
    st.session_state.llm = None
    st.session_state.toolkit = None

    # Remove active agent executor from session state
    st.session_state.pop("agent_executor", None)

    st.toast("System fully reset. Memory wiped!", icon="🔄")


# Perform a soft reset by clearing chat history while keeping LLM and database active
def reset_chat_display():
    """
    Triggered by the 'Clear Conversation' button.
    Performs a 'Soft Reset': clears chat history (and conversation context
    for stateless LangGraph) while keeping the LLM and database connection active.
    """
    # Clear message history while preserving active LLM and database toolkit
    st.session_state.messages = []

    st.toast("Conversation cleared! Context reset.", icon="🧹")


# Invalidate the active agent executor to apply a new language prompt
def change_on_lan():
    """
    Triggered when the user modifies the 'Language' selection in the sidebar.
    Removes the current agent executor so the new language preference is
    injected into the Agent's system prompt on the next run.
    """
    # Remove active agent executor so it rebuilds with the updated language prompt
    st.session_state.pop("agent_executor", None)

    st.toast("Language preference updated! Reconfiguring AI Agent...", icon="🌐")
