# Copilot Instructions for dashwomen

## Project Overview
This is a Streamlit dashboard visualizing global Women, Peace, and Security (WPS) indicators. The main app is in `app.py`, using data from `data/wps_data.csv` and dependencies listed in `requirements.txt`.

## Architecture & Data Flow
- **Single-file app**: All logic is in `app.py`.
- **Data loading**: Uses `pandas.read_csv` to load `data/wps_data.csv` (columns: Country, Intimate_Partner_Violence, Community_Safety, Political_Violence, Proximity_Conflict, Region).
- **Indicator dictionary**: `variables_info` maps indicator keys to display names, descriptions, and custom color scales for choropleth maps.
- **Visualization**: Uses Plotly Express for choropleth maps, colored by the selected indicator.
- **UI Customization**: Custom CSS is injected via `st.markdown` for branding and style.

## Developer Workflows
- **Run the dashboard**: `streamlit run app.py` (use PowerShell on Windows).
- **Dependencies**: Install with `pip install -r requirements.txt`.
- **Data updates**: Place new CSVs in `data/` and update the file path in `app.py` if needed.
- **No tests or build scripts**: There are no automated tests or build steps.

## Project-Specific Patterns
- **Indicator selection**: Sidebar uses `st.sidebar.selectbox` to choose which indicator to display.
- **Color scales**: Each indicator has a custom color scale for map visualization, defined in `variables_info`.
- **Caching**: Data loading is cached with `@st.cache_data` for performance.
- **Hardcoded paths**: The CSV path is absolute; update if moving the project.
- **French/English mix**: Some UI and comments are in French.

## Integration Points
- **External libraries**: Streamlit, pandas, plotly (see `requirements.txt`).
- **No API calls or external services**: All data is local.

## Conventions
- **File structure**: Main app in `app.py`, data in `data/`, dependencies in `requirements.txt`.
- **No test, agent, or rules files**: No additional agent instructions or conventions found.

## Example: Adding a New Indicator
1. Add a column to `data/wps_data.csv`.
2. Add an entry to `variables_info` in `app.py` with name, description, and color scale.
3. The new indicator will appear in the sidebar selector.

---
If any section is unclear or missing, please provide feedback to improve these instructions.
