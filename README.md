# NWS Weather Forecast App

A single-page Streamlit application that provides detailed weather forecasts using the National Weather Service (NWS) API, enhanced with AI-powered summaries and interactive Q&A capabilities powered by Google Gemini.

## Overview

This application allows users to:
- Enter a US ZIP code to find the nearest town and coordinates
- View detailed weather forecasts from the National Weather Service in a table format
- See active weather alerts displayed prominently in red
- Get AI-generated natural language summaries of weather forecasts
- Ask questions about the weather forecast in an interactive chat interface with conversation memory

## Features

### 📍 Location Lookup
- Enter any 5-digit US ZIP code
- Automatic geocoding using multiple fallback services (Zippopotam.us and Nominatim)
- Displays town name and coordinates
- Validates ZIP code format and location

### 🌤️ Weather Forecast
- 7-day weather forecast from the National Weather Service
- Displayed in a clean table format with columns:
  - Period
  - Temperature
  - Precipitation
  - Wind
  - Forecast (short description)
  - Detailed forecast
- Active weather alerts displayed in red boxes at the top (if any exist)

### 📝 AI-Powered Summary
- Natural language summary of the weather forecast
- Generated using Google Gemini 2.5 Flash-Lite
- Highlights key weather patterns and conditions

### 💬 Interactive Chat
- Ask questions about the weather forecast
- AI-powered answers using Google Gemini 2.5 Flash-Lite
- Conversation history maintained across questions
- Context-aware responses based on the current forecast

## Requirements

- Python 3.8 or higher
- Virtual environment (recommended)
- Google API key for Gemini (optional, but required for AI features)

## Installation

### 1. Clone or Navigate to Project Directory

```bash
cd NWS-LangChain-Single-App
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

**Note:** The application will work without the Google API key, but AI features (forecast summaries and Q&A) will be disabled.

### Getting a Google API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the API key
5. Add it to your `.env` file as shown above

## Running the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`.

## Usage

1. **Enter ZIP Code**: Type a valid 5-digit US ZIP code in the input box at the top of the page
2. **View Forecast**: The page will automatically:
   - Find the location and display town name and coordinates
   - Fetch and display weather alerts (if any) in red boxes
   - Show the weather forecast in a table
   - Generate an AI summary (if API key is configured)
3. **Ask Questions**: Use the chat interface at the bottom to ask questions about the weather forecast

## Dependencies

- `streamlit>=1.28.0` - Web application framework
- `requests>=2.31.0` - HTTP library for API calls
- `langchain>=0.1.0` - LLM framework for AI integration
- `langchain-core>=0.1.0` - Core LangChain functionality
- `langchain-community>=0.1.0` - Community integrations
- `langchain-google-genai>=1.0.0` - Google Gemini integration
- `python-dotenv>=1.0.0` - Environment variable management
- `pandas>=2.0.0` - Data manipulation for table display

## External APIs

### National Weather Service API
- **Base URL**: `https://api.weather.gov`
- **Requires**: User-Agent header
- **API Key**: Not required (free, public API)
- Provides weather forecasts and alerts for US locations

### Google Gemini API
- **Model**: `gemini-2.5-flash-lite` (free tier)
- **Requires**: API key in `.env` file
- Used for: Forecast summaries and Q&A chat

### Geocoding Services
- **Zippopotam.us**: Primary ZIP code geocoding service
- **Nominatim (OpenStreetMap)**: Fallback geocoding service

## Project Structure

```
NWS-LangChain-Single-App/
├── app.py              # Main single-page Streamlit application
├── utils.py            # Utility functions (geocoding, API calls, AI integration)
├── requirements.txt    # Python dependencies
├── .env                # Environment variables (create this file)
└── README.md           # This file
```

## Error Handling

The application includes comprehensive error handling for:
- Invalid ZIP code formats
- Geocoding failures (with fallback services)
- NWS API errors
- Network connectivity issues
- Google API quota limits
- Missing API keys

## Limitations

1. **US ZIP Codes Only**: The application currently supports only US ZIP codes
2. **NWS Coverage**: Weather data is only available for locations within NWS coverage areas
3. **API Dependencies**: Requires internet connection and API availability
4. **Gemini API Key**: AI features require a valid Google API key
5. **Free Tier Limits**: Google Gemini free tier has rate limits (typically 20 requests per day)

## Troubleshooting

### Application won't start
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that you're using Python 3.8 or higher
- Verify Streamlit is installed: `pip show streamlit`

### ZIP code not found
- Verify the ZIP code is a valid 5-digit US ZIP code
- Check your internet connection
- Try a different ZIP code

### AI features not working
- Verify your `.env` file exists in the project root
- Check that `GOOGLE_API_KEY` is set correctly in `.env`
- Ensure you haven't exceeded the free tier API quota
- Check the terminal for error messages

### Forecast not loading
- Check your internet connection
- Verify the NWS API is accessible
- Try a different ZIP code
- Check the terminal for error messages

## License

This project uses:
- **NWS API**: Public domain data from NOAA
- **Streamlit**: Apache License 2.0
- **LangChain**: MIT License
- **Google Gemini**: Subject to Google's Terms of Service

## Acknowledgments

- **National Weather Service** for providing free, public weather data
- **Google** for Gemini AI capabilities
- **Streamlit** for the web framework
- **LangChain** for LLM integration tools

