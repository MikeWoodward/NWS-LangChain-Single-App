"""Single-page NWS Weather Forecast app with ZIP code entry, forecast table, AI summary, and chatbot."""
import streamlit as st
import uuid
import html
from utils import (
    geocode_zip_code,
    get_grid_point,
    get_forecast,
    get_alerts,
    forecast_to_dataframe,
    init_gemini_model,
    generate_forecast_summary,
    get_or_create_conversation_memory,
    answer_weather_question
)
from langchain_core.messages import HumanMessage, AIMessage

st.set_page_config(
    page_title="NWS Weather Forecast",
    page_icon="🌤️",
    layout="wide"
)

# Initialize session state
if "gemini_model" not in st.session_state:
    st.session_state.gemini_model = init_gemini_model()

if "zip_code" not in st.session_state:
    st.session_state.zip_code = None

if "current_town_name" not in st.session_state:
    st.session_state.current_town_name = None

if "current_coords" not in st.session_state:
    st.session_state.current_coords = None

if "current_forecast_data" not in st.session_state:
    st.session_state.current_forecast_data = None

if "current_alerts" not in st.session_state:
    st.session_state.current_alerts = []

if "forecast_summary" not in st.session_state:
    st.session_state.forecast_summary = None

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Title
st.title("🌤️ National Weather Service Forecast")

# ZIP code input at the top
st.markdown("---")
zip_code_input = st.text_input(
    "Enter US ZIP Code",
    placeholder="e.g., 10001",
    help="Enter a 5-digit US ZIP code",
    key="zip_code_input"
)

# Process ZIP code when entered
if zip_code_input:
    zip_code = zip_code_input.strip()
    
    # Validate ZIP code format
    if not zip_code.isdigit() or len(zip_code) != 5:
        st.error("Please enter a valid 5-digit US ZIP code.")
    else:
        # Check if this is a new ZIP code
        if st.session_state.zip_code != zip_code:
            # Reset state for new ZIP code
            st.session_state.zip_code = zip_code
            st.session_state.current_town_name = None
            st.session_state.current_coords = None
            st.session_state.current_forecast_data = None
            st.session_state.current_alerts = []
            st.session_state.forecast_summary = None
            st.session_state.conversation_id = str(uuid.uuid4())
            st.session_state.chat_history = []
            if "conversation_memories" in st.session_state:
                st.session_state.conversation_memories = {}
            
            # Geocode ZIP code
            with st.spinner("Finding location..."):
                coords = geocode_zip_code(zip_code)
                
                if coords:
                    lat, lon, town_name = coords
                    st.session_state.current_town_name = town_name
                    st.session_state.current_coords = (lat, lon)
                    
                    # Get NWS grid point and forecast
                    with st.spinner("Loading weather forecast..."):
                        grid_data = get_grid_point(lat, lon)
                        
                        if grid_data and "properties" in grid_data:
                            props = grid_data["properties"]
                            forecast_url = props.get("forecast")
                            alerts_url = props.get("alerts")
                            
                            if forecast_url:
                                forecast_data = get_forecast(forecast_url)
                                
                                if forecast_data:
                                    st.session_state.current_forecast_data = forecast_data
                                    
                                    # Get alerts if URL is available
                                    if alerts_url:
                                        alerts = get_alerts(alerts_url)
                                        st.session_state.current_alerts = alerts
                                    else:
                                        st.session_state.current_alerts = []
                                    
                                    st.rerun()
                                else:
                                    st.error("Failed to retrieve forecast data.")
                            else:
                                st.error("Forecast URL not found in grid point data.")
                        else:
                            st.error("Failed to get grid point information.")
                else:
                    st.error(
                        f"Could not find coordinates for ZIP code {zip_code}. "
                        "Please verify the ZIP code is correct and try again. "
                        "Note: Only US ZIP codes are supported."
                    )

# Display content if we have forecast data
if st.session_state.current_forecast_data:
    st.markdown("---")
    
    # Location info
    if st.session_state.current_town_name:
        town_name = st.session_state.current_town_name
        st.subheader(f"📍 Location: {town_name}")
        
        if st.session_state.current_coords:
            lat, lon = st.session_state.current_coords
            st.caption(f"Coordinates: {lat:.4f}°N, {lon:.4f}°W")
    
    st.markdown("---")
    
    # Display alerts in red if they exist
    if st.session_state.current_alerts:
        for alert in st.session_state.current_alerts:
            event = alert.get("event", "Weather Alert")
            headline = alert.get("headline", "")
            description = alert.get("description", "")
            instruction = alert.get("instruction", "")
            
            # Build alert content
            alert_parts = [f"<strong>{html.escape(event)}</strong>"]
            if headline:
                alert_parts.append(f"<br><strong>{html.escape(headline)}</strong>")
            if description:
                # Truncate very long descriptions
                desc = html.escape(description)
                if len(desc) > 500:
                    desc = desc[:500] + "..."
                alert_parts.append(f"<br><br>{desc}")
            if instruction:
                inst = html.escape(instruction)
                if len(inst) > 300:
                    inst = inst[:300] + "..."
                alert_parts.append(f"<br><br><em>{inst}</em>")
            
            alert_html = "".join(alert_parts)
            
            st.markdown(
                f'<div style="background-color: #ff4444; color: white; padding: 15px; border-radius: 5px; margin-bottom: 10px; border-left: 5px solid #cc0000;">{alert_html}</div>',
                unsafe_allow_html=True
            )
    
    st.markdown("---")
    
    # Forecast table
    st.subheader("🌤️ Weather Forecast")
    forecast_df = forecast_to_dataframe(st.session_state.current_forecast_data)
    
    if forecast_df is not None:
        st.dataframe(forecast_df, width='stretch', hide_index=True)
    else:
        st.warning("Unable to display forecast as table.")
    
    st.markdown("---")
    
    # AI Summary
    if st.session_state.gemini_model:
        st.subheader("📝 Forecast Summary")
        
        if st.session_state.forecast_summary is None:
            with st.spinner("Generating forecast summary..."):
                summary = generate_forecast_summary(
                    st.session_state.current_forecast_data,
                    st.session_state.current_town_name,
                    st.session_state.gemini_model
                )
                st.session_state.forecast_summary = summary
                st.markdown(summary)
        else:
            st.markdown(st.session_state.forecast_summary)
    else:
        st.info(
            "💡 **Tip:** Set up your Google API key in a `.env` file to enable "
            "AI-generated forecast summaries."
        )
    
    st.markdown("---")
    
    # Chatbot interface
    st.subheader("💬 Ask About the Weather")
    
    if st.session_state.gemini_model is None:
        st.warning(
            "⚠️ **Google Gemini API key not found.** Please create a `.env` file "
            "with `GOOGLE_API_KEY` to enable the Q&A feature."
        )
    else:
        # Get conversation memory
        memory = get_or_create_conversation_memory(
            st.session_state.conversation_id
        )
        
        # Load messages from memory
        messages = memory.messages
        
        # Display conversation history above input
        if messages:
            st.markdown("### Conversation History")
            
            # Display all messages in order (newest at bottom)
            for msg in messages:
                if isinstance(msg, HumanMessage):
                    with st.chat_message("user"):
                        st.write(msg.content)
                elif isinstance(msg, AIMessage):
                    with st.chat_message("assistant"):
                        st.write(msg.content)
        
        # Chat input at the bottom
        user_question = st.chat_input("Ask a question about the weather forecast...")
        
        if user_question:
            # Get AI response (this will save to memory)
            with st.spinner("Thinking..."):
                answer = answer_weather_question(
                    user_question,
                    st.session_state.current_forecast_data,
                    st.session_state.current_town_name,
                    st.session_state.conversation_id,
                    st.session_state.gemini_model
                )
            
            # Rerun to refresh the page with updated history from memory
            st.rerun()

else:
    # Initial state - no ZIP code entered yet
    st.info("👆 Enter a US ZIP code above to get started.")

