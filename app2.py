import streamlit as st
import pandas as pd
import plotly.express as px

# =========================
# Configuration
# =========================
st.set_page_config(page_title="WPS Carte mondiale", layout="wide")
st.markdown("""
    <style>
        .stApp {
            background-color: #E8D9FF;
            font-family: 'Times New Roman', serif !important;
            color: #0b0b0b !important;
        }
        h1 {
            color: #8B0000 !important;
            font-family: 'Times New Roman', serif !important;
        }
         /* 📏 Texte normal un peu plus grand */
    p, li, label, span, div, input, select, textarea {
        font-size: 20px !important;  /* Taille augmentée ici */
        font-family: 'Times New Roman', serif !important;
    }
        h2, h3, h4, h5, h6, p, label, .stMarkdown, .stTextInput, .stSelectbox, .stRadio, .stSidebar, .css-1v0mbdj, .css-1c7y2kd, .css-1d391kg, .css-1v0mbdj, .css-1c7y2kd, .css-1d391kg {
            color: #0b0b0b !important;
            font-family: 'Times New Roman', serif !important;
        }
        [data-testid="stSidebar"] {
            background-color: #E37EFF !important;
            font-family: 'Times New Roman', serif !important;
        }
        [data-testid="stSidebar"] * {
            color: #0b0b0b !important;
            font-family: 'Times New Roman', serif !important;
        }
        .stButton>button, .stTextInput>div>input, .stSelectbox>div>div>div {
            background-color: #fff !important;
            color: #0b0b0b !important;
            font-family: 'Times New Roman', serif !important;
        }
        header[data-testid="stHeader"] {
            background-color: #E37EFF !important;
        }
    </style>
    """, unsafe_allow_html=True)

# Nouvelle répartition stricte des régions (chaque pays n'a qu'une région, autres labels supprimés)
country_region_map = {}
# Developed Countries
for c in ["Australia", "Austria", "Belgium", "Canada", "Denmark", "Finland", "France", "Germany", "Greece", "Iceland", "Ireland", "Israel", "Italy", "Japan", "Luxembourg", "Malta", "Netherlands", "New Zealand", "Norway", "Portugal", "Singapore", "South Korea", "Spain", "Sweden", "Switzerland", "United Kingdom", "United States of America"]:
    country_region_map[c] = "Developed Countries"
# Fragile States
for c in ["Afghanistan", "Burkina Faso", "Burundi", "Cameroon", "Central African Republic", "Chad", "Comoros", "Congo", "Democratic Republic of the Congo", "Ethiopia", "Guinea-Bissau", "Haiti", "Iraq", "Kosovo", "Lebanon", "Libya", "Mali", "Mozambique", "Myanmar", "Niger", "Nigeria", "Palestine", "Papua New Guinea", "Solomon Islands", "Somalia", "South Sudan", "Sudan", "Syrian Arab Republic", "Timor-Leste", "Ukraine", "Venezuela", "Yemen", "Zimbabwe"]:
    country_region_map[c] = "Fragile States"
# Central and Eastern Europe and Central Asia
for c in ["Albania", "Armenia", "Azerbaijan", "Belarus", "Bosnia and Herzegovina", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Estonia", "Georgia", "Hungary", "Kazakhstan", "Kosovo", "Kyrgyzstan", "Latvia", "Lithuania", "Moldova", "Montenegro", "North Macedonia", "Poland", "Romania", "Russian Federation", "Serbia", "Slovakia", "Slovenia", "Tajikistan", "Türkiye", "Turkmenistan", "Ukraine", "Uzbekistan"]:
    country_region_map[c] = "Central and Eastern Europe and Central Asia"
# East Asia and the Pacific
for c in ["Cambodia", "China", "Fiji", "Hong Kong", "Indonesia", "Lao PDR", "Malaysia", "Mongolia", "Myanmar", "Papua New Guinea", "Philippines", "Samoa", "Solomon Islands", "Taiwan", "Thailand", "Timor-Leste", "Tonga", "Vanuatu", "Viet Nam"]:
    country_region_map[c] = "East Asia and the Pacific"
# Latin America and the Caribbean
for c in ["Argentina", "Barbados", "Belize", "Bolivia", "Brazil", "Chile", "Colombia", "Costa Rica", "Dominican Republic", "Ecuador", "El Salvador", "Guatemala", "Guyana", "Haiti", "Honduras", "Jamaica", "Mexico", "Nicaragua", "Panama", "Paraguay", "Peru", "Puerto Rico", "Suriname", "Trinidad and Tobago", "Uruguay", "Venezuela"]:
    country_region_map[c] = "Latin America and the Caribbean"
# Middle East and North Africa
for c in ["Algeria", "Bahrain", "Egypt", "Iran", "Iraq", "Jordan", "Kuwait", "Lebanon", "Libya", "Morocco", "Oman", "Palestine", "Qatar", "Saudi Arabia", "Syria", "Tunisia", "United Arab Emirates", "Yemen"]:
    country_region_map[c] = "Middle East and North Africa"
# South Asia
for c in ["Afghanistan", "Bangladesh", "Bhutan", "India", "Maldives", "Nepal", "Pakistan", "Sri Lanka"]:
    country_region_map[c] = "South Asia"
# Sub-Saharan Africa
for c in ["Angola", "Benin", "Botswana", "Burkina Faso", "Burundi", "Cabo Verde", "Cameroon", "Central African Republic", "Chad", "Comoros", "Congo", "Côte d’Ivoire", "Democratic Republic of the Congo", "Djibouti", "Equatorial Guinea", "Eswatini", "Ethiopia", "Gabon", "Gambia", "Ghana", "Guinea", "Guinea-Bissau", "Kenya", "Lesotho", "Liberia", "Madagascar", "Malawi", "Mali", "Mauritania", "Mauritius", "Mozambique", "Namibia", "Niger", "Nigeria", "Rwanda", "Sao Tome and Príncipe", "Senegal", "Seychelles", "Sierra Leone", "Somalia", "South Africa", "South Sudan", "Sudan", "Tanzania", "Togo", "Uganda", "Zambia", "Zimbabwe"]:
    country_region_map[c] = "Sub-Saharan Africa"

# Navigation entre pages
page = st.sidebar.radio(
    "Choisir une page :",
    [
        "Carte mondiale",
        "WPS - évolution par pays",
        "Corrélation WPS-GDP",
        "Témoins",
        "Témoignages publiés"
    ]
)

# =========================
# PAGE 2 : WPS - évolution par pays
# =========================
if page == "WPS - évolution par pays":
    st.markdown("<h1 style='color:#8B0000; font-family:Times New Roman;'>Évolution de l'indice WPS par pays et par année</h1>", unsafe_allow_html=True)
    import os
    wps_wide_path = os.path.join("data", "WPS_all_years_wide.csv")
    df_wps = pd.read_csv(wps_wide_path)

    # Reshape for plotting
    id_vars = ["Country", "Region"] if "Region" in df_wps.columns else ["Country"]
    value_vars = [col for col in df_wps.columns if col not in id_vars]
    df_long = df_wps.melt(id_vars=id_vars, value_vars=value_vars, var_name="Year", value_name="WPS")
    df_long["Year"] = df_long["Year"].astype(str)

    # Apply your region mapping
    df_long["Region"] = df_long["Country"].map(country_region_map)

    region_options = sorted(set([r for r in df_long["Region"].dropna().unique()]))
    selected_region = st.sidebar.selectbox("Choisir une région :", ["Toutes les régions"] + region_options)

    if selected_region != "Toutes les régions":
        countries_in_region = sorted(df_long[df_long["Region"] == selected_region]["Country"].unique())
        country_options = countries_in_region
        df_plot = df_long[df_long["Region"] == selected_region]
    else:
        country_options = sorted(df_long["Country"].unique())
        df_plot = df_long.copy()

    clear_selection = st.sidebar.checkbox("Tout désélectionner", value=False)
    if clear_selection:
        selected_countries = st.sidebar.multiselect("Choisir les pays à afficher :", country_options, default=[])
    else:
        selected_countries = st.sidebar.multiselect("Choisir les pays à afficher :", country_options, default=country_options)
    df_plot = df_plot[df_plot["Country"].isin(selected_countries)]

    if not df_plot.empty:
        fig_line = px.line(
            df_plot,
            x="Year",
            y="WPS",
            color="Country",
            markers=True,
            labels={"Year": "Année", "WPS": "Indice WPS", "Country": "Pays"},
            title="Évolution de l'indice WPS par pays"
        )
        if len(df_plot["Country"].unique()) == 1:
            fig_line.update_traces(line=dict(color="#C71585", width=4), marker=dict(color="#C71585"))
        fig_line.update_layout(
            font=dict(family="Times New Roman", size=14, color="#0b0b0b"),
            legend=dict(font=dict(color="#0b0b0b")),
            xaxis=dict(tickfont=dict(color="#0b0b0b"), title=dict(font=dict(color="#0b0b0b"))),
            yaxis=dict(tickfont=dict(color="#0b0b0b"), title=dict(font=dict(color="#0b0b0b"))),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=40, r=20, t=40, b=60)
        )
        st.plotly_chart(fig_line, use_container_width=True)
    else:
        st.info("Aucune donnée disponible pour ce filtre.")

# =========================
# Chargement des données
# =========================
@st.cache_data
def load_data():
    df1 = pd.read_csv(r"D:\Shawel\M2 Data Science\MoSEF Cours\Dashboards\dashwomen\data\wps_2.csv")
    if 'Region' in df1.columns:
        df1['Region'] = df1['Region'].fillna('Inconnu').astype(str)
    return df1

df = load_data()  

# Nouvelle répartition stricte des régions (chaque pays n'a qu'une région, autres labels supprimés)
country_region_map = {}
# Developed Countries
for c in ["Australia","Austria","Belgium","Canada","Denmark","Finland","France","Germany","Greece","Iceland","Ireland","Israel","Italy","Japan","Luxembourg","Malta","Netherlands","New Zealand","Norway","Portugal","Singapore","South Korea","Spain","Sweden","Switzerland","United Kingdom","United States of America"]:
    country_region_map[c] = "Developed Countries"
# Fragile States
for c in ["Afghanistan","Burkina Faso","Burundi","Cameroon","Central African Republic","Chad","Comoros","Congo","Democratic Republic of the Congo","Ethiopia","Guinea-Bissau","Haiti","Iraq","Kosovo","Lebanon","Libya","Mali","Mozambique","Myanmar","Niger","Nigeria","Palestine","Papua New Guinea","Solomon Islands","Somalia","South Sudan","Sudan","Syrian Arab Republic","Timor-Leste","Ukraine","Venezuela","Yemen","Zimbabwe"]:
    country_region_map[c] = "Fragile States"
# Central and Eastern Europe and Central Asia
for c in ["Albania","Armenia","Azerbaijan","Belarus","Bosnia and Herzegovina","Bulgaria","Croatia","Cyprus","Czechia","Estonia","Georgia","Hungary","Kazakhstan","Kosovo","Kyrgyzstan","Latvia","Lithuania","Moldova","Montenegro","North Macedonia","Poland","Romania","Russian Federation","Serbia","Slovakia","Slovenia","Tajikistan","Türkiye","Turkmenistan","Ukraine","Uzbekistan"]:
    country_region_map[c] = "Central and Eastern Europe and Central Asia"
# East Asia and the Pacific
for c in ["Cambodia","China","Fiji","Hong Kong","Indonesia","Lao PDR","Malaysia","Mongolia","Myanmar","Papua New Guinea","Philippines","Samoa","Solomon Islands","Taiwan","Thailand","Timor-Leste","Tonga","Vanuatu","Viet Nam"]:
    country_region_map[c] = "East Asia and the Pacific"
# Latin America and the Caribbean
for c in ["Argentina","Barbados","Belize","Bolivia","Brazil","Chile","Colombia","Costa Rica","Dominican Republic","Ecuador","El Salvador","Guatemala","Guyana","Haiti","Honduras","Jamaïque","Mexico","Nicaragua","Panama","Paraguay","Peru","Puerto Rico","Suriname","Trinidad and Tobago","Uruguay","Venezuela"]:
    country_region_map[c] = "Latin America and the Caribbean"
# Middle East and North Africa
for c in ["Algeria","Bahrain","Egypt","Iran","Iraq","Jordan","Kuwait","Lebanon","Libya","Morocco","Oman","Palestine","Qatar","Saudi Arabia","Syria","Tunisia","United Arab Emirates","Yemen"]:
    country_region_map[c] = "Middle East and North Africa"
# South Asia
for c in ["Afghanistan","Bangladesh","Bhutan","India","Maldives","Nepal","Pakistan","Sri Lanka"]:
    country_region_map[c] = "South Asia"
# Sub-Saharan Africa
for c in ["Angola","Benin","Botswana","Burkina Faso","Burundi","Cabo Verde","Cameroon","Central African Republic","Chad","Comoros","Congo","Côte d’Ivoire","Democratic Republic of the Congo","Djibouti","Equatorial Guinea","Eswatini","Ethiopia","Gabon","Gambia","Ghana","Guinea","Guinea-Bissau","Kenya","Lesotho","Liberia","Madagascar","Malawi","Mali","Mauritania","Mauritius","Mozambique","Namibia","Niger","Nigeria","Rwanda","Sao Tome and Príncipe","Senegal","Seychelles","Sierra Leone","Somalia","South Africa","South Sudan","Sudan","Tanzania","Togo","Uganda","Zambia","Zimbabwe"]:
    country_region_map[c] = "Sub-Saharan Africa"

# Met à jour la colonne Region selon le mapping, supprime tout label non listé
df["Region"] = df["Country"].map(country_region_map)

# === Nouvelle répartition des régions ===
country_region_map = {
    # Developed Countries
    "Australia": "Developed Countries", "Austria": "Developed Countries", "Belgium": "Developed Countries", "Canada": "Developed Countries", "Denmark": "Developed Countries", "Finland": "Developed Countries", "France": "Developed Countries", "Germany": "Developed Countries", "Greece": "Developed Countries", "Iceland": "Developed Countries", "Ireland": "Developed Countries", "Israel": "Developed Countries", "Italy": "Developed Countries", "Japan": "Developed Countries", "Luxembourg": "Developed Countries", "Malta": "Developed Countries", "Netherlands": "Developed Countries", "New Zealand": "Developed Countries", "Norway": "Developed Countries", "Portugal": "Developed Countries", "Singapore": "Developed Countries", "South Korea": "Developed Countries", "Spain": "Developed Countries", "Sweden": "Developed Countries", "Switzerland": "Developed Countries", "United Kingdom": "Developed Countries", "United States of America": "Developed Countries",
    # Fragile States
    "Afghanistan": "Fragile States", "Burkina Faso": "Fragile States", "Burundi": "Fragile States", "Cameroon": "Fragile States", "Central African Republic": "Fragile States", "Chad": "Fragile States", "Comoros": "Fragile States", "Congo": "Fragile States", "Democratic Republic of the Congo": "Fragile States", "Ethiopia": "Fragile States", "Guinea-Bissau": "Fragile States", "Haiti": "Fragile States", "Iraq": "Fragile States", "Kosovo": "Fragile States", "Lebanon": "Fragile States", "Libya": "Fragile States", "Mali": "Fragile States", "Mozambique": "Fragile States", "Myanmar": "Fragile States", "Niger": "Fragile States", "Nigeria": "Fragile States", "Palestine": "Fragile States", "Papua New Guinea": "Fragile States", "Solomon Islands": "Fragile States", "Somalia": "Fragile States", "South Sudan": "Fragile States", "Sudan": "Fragile States", "Syrian Arab Republic": "Fragile States", "Timor-Leste": "Fragile States", "Ukraine": "Fragile States", "Venezuela": "Fragile States", "Yemen": "Fragile States", "Zimbabwe": "Fragile States",
    # Central and Eastern Europe and Central Asia
    "Albania": "Central and Eastern Europe and Central Asia", "Armenia": "Central and Eastern Europe and Central Asia", "Azerbaijan": "Central and Eastern Europe and Central Asia", "Belarus": "Central and Eastern Europe and Central Asia", "Bosnia and Herzegovina": "Central and Eastern Europe and Central Asia", "Bulgaria": "Central and Eastern Europe and Central Asia", "Croatia": "Central and Eastern Europe and Central Asia", "Cyprus": "Central and Eastern Europe and Central Asia", "Czechia": "Central and Eastern Europe and Central Asia", "Estonia": "Central and Eastern Europe and Central Asia", "Georgia": "Central and Eastern Europe and Central Asia", "Hungary": "Central and Eastern Europe and Central Asia", "Kazakhstan": "Central and Eastern Europe and Central Asia", "Kosovo": "Central and Eastern Europe and Central Asia", "Kyrgyzstan": "Central and Eastern Europe and Central Asia", "Latvia": "Central and Eastern Europe and Central Asia", "Lithuania": "Central and Eastern Europe and Central Asia", "Moldova": "Central and Eastern Europe and Central Asia", "Montenegro": "Central and Eastern Europe and Central Asia", "North Macedonia": "Central and Eastern Europe and Central Asia", "Poland": "Central and Eastern Europe and Central Asia", "Romania": "Central and Eastern Europe and Central Asia", "Russian Federation": "Central and Eastern Europe and Central Asia", "Serbia": "Central and Eastern Europe and Central Asia", "Slovakia": "Central and Eastern Europe and Central Asia", "Slovenia": "Central and Eastern Europe and Central Asia", "Tajikistan": "Central and Eastern Europe and Central Asia", "Türkiye": "Central and Eastern Europe and Central Asia", "Turkmenistan": "Central and Eastern Europe and Central Asia", "Ukraine": "Central and Eastern Europe and Central Asia", "Uzbekistan": "Central and Eastern Europe and Central Asia",
    # East Asia and the Pacific
    "Cambodia": "East Asia and the Pacific", "China": "East Asia and the Pacific", "Fiji": "East Asia and the Pacific", "Hong Kong": "East Asia and the Pacific", "Indonesia": "East Asia and the Pacific", "Lao PDR": "East Asia and the Pacific", "Malaysia": "East Asia and the Pacific", "Mongolia": "East Asia and the Pacific", "Myanmar": "East Asia and the Pacific", "Papua New Guinea": "East Asia and the Pacific", "Philippines": "East Asia and the Pacific", "Samoa": "East Asia and the Pacific", "Solomon Islands": "East Asia and the Pacific", "Taiwan": "East Asia and the Pacific", "Thailand": "East Asia and the Pacific", "Timor-Leste": "East Asia and the Pacific", "Tonga": "East Asia and the Pacific", "Vanuatu": "East Asia and the Pacific", "Viet Nam": "East Asia and the Pacific",
    # Latin America and the Caribbean
    "Argentina": "Latin America and the Caribbean", "Barbados": "Latin America and the Caribbean", "Belize": "Latin America and the Caribbean", "Bolivia": "Latin America and the Caribbean", "Brazil": "Latin America and the Caribbean", "Chile": "Latin America and the Caribbean", "Colombia": "Latin America and the Caribbean", "Costa Rica": "Latin America and the Caribbean", "Dominican Republic": "Latin America and the Caribbean", "Ecuador": "Latin America and the Caribbean", "El Salvador": "Latin America and the Caribbean", "Guatemala": "Latin America and the Caribbean", "Guyana": "Latin America and the Caribbean", "Haiti": "Latin America and the Caribbean", "Honduras": "Latin America and the Caribbean", "Jamaica": "Latin America and the Caribbean", "Mexico": "Latin America and the Caribbean", "Nicaragua": "Latin America and the Caribbean", "Panama": "Latin America and the Caribbean", "Paraguay": "Latin America and the Caribbean", "Peru": "Latin America and the Caribbean", "Puerto Rico": "Latin America and the Caribbean", "Suriname": "Latin America and the Caribbean", "Trinidad and Tobago": "Latin America and the Caribbean", "Uruguay": "Latin America and the Caribbean", "Venezuela": "Latin America and the Caribbean",
    # Middle East and North Africa
    "Algeria": "Middle East and North Africa", "Bahrain": "Middle East and North Africa", "Egypt": "Middle East and North Africa", "Iran": "Middle East and North Africa", "Iraq": "Middle East and North Africa", "Jordan": "Middle East and North Africa", "Kuwait": "Middle East and North Africa", "Lebanon": "Middle East and North Africa", "Libya": "Middle East and North Africa", "Morocco": "Middle East and North Africa", "Oman": "Middle East and North Africa", "Palestine": "Middle East and North Africa", "Qatar": "Middle East and North Africa", "Saudi Arabia": "Middle East and North Africa", "Syria": "Middle East and North Africa", "Tunisia": "Middle East and North Africa", "United Arab Emirates": "Middle East and North Africa", "Yemen": "Middle East and North Africa",
    # South Asia
    "Afghanistan": "South Asia", "Bangladesh": "South Asia", "Bhutan": "South Asia", "India": "South Asia", "Maldives": "South Asia", "Nepal": "South Asia", "Pakistan": "South Asia", "Sri Lanka": "South Asia",
    # Sub-Saharan Africa
    "Angola": "Sub-Saharan Africa", "Benin": "Sub-Saharan Africa", "Botswana": "Sub-Saharan Africa", "Burkina Faso": "Sub-Saharan Africa", "Burundi": "Sub-Saharan Africa", "Cabo Verde": "Sub-Saharan Africa", "Cameroon": "Sub-Saharan Africa", "Central African Republic": "Sub-Saharan Africa", "Chad": "Sub-Saharan Africa", "Comoros": "Sub-Saharan Africa", "Congo": "Sub-Saharan Africa", "Côte d’Ivoire": "Sub-Saharan Africa", "Democratic Republic of the Congo": "Sub-Saharan Africa", "Djibouti": "Sub-Saharan Africa", "Equatorial Guinea": "Sub-Saharan Africa", "Eswatini": "Sub-Saharan Africa", "Ethiopia": "Sub-Saharan Africa", "Gabon": "Sub-Saharan Africa", "Gambia": "Sub-Saharan Africa", "Ghana": "Sub-Saharan Africa", "Guinea": "Sub-Saharan Africa", "Guinea-Bissau": "Sub-Saharan Africa", "Kenya": "Sub-Saharan Africa", "Lesotho": "Sub-Saharan Africa", "Liberia": "Sub-Saharan Africa", "Madagascar": "Sub-Saharan Africa", "Malawi": "Sub-Saharan Africa", "Mali": "Sub-Saharan Africa", "Mauritania": "Sub-Saharan Africa", "Mauritius": "Sub-Saharan Africa", "Mozambique": "Sub-Saharan Africa", "Namibia": "Sub-Saharan Africa", "Niger": "Sub-Saharan Africa", "Nigeria": "Sub-Saharan Africa", "Rwanda": "Sub-Saharan Africa", "Sao Tome and Príncipe": "Sub-Saharan Africa", "Senegal": "Sub-Saharan Africa", "Seychelles": "Sub-Saharan Africa", "Sierra Leone": "Sub-Saharan Africa", "Somalia": "Sub-Saharan Africa", "South Africa": "Sub-Saharan Africa", "South Sudan": "Sub-Saharan Africa", "Sudan": "Sub-Saharan Africa", "Tanzania": "Sub-Saharan Africa", "Togo": "Sub-Saharan Africa", "Uganda": "Sub-Saharan Africa", "Zambia": "Sub-Saharan Africa", "Zimbabwe": "Sub-Saharan Africa"
}

# Met à jour la colonne Region selon le mapping
df["Region"] = df["Country"].map(country_region_map).fillna(df["Region"])

# =========================
# Dictionnaire des indicateurs
# =========================
variables_info = {
    'Intimate_Partner_Violence': {
        'name': "Intimate Partner Violence 2018",
        'description': "Pourcentage de femmes âgées de 15 à 49 ans ayant subi des violences physiques ou sexuelles commises par leur partenaire intime au cours des 12 mois précédant l’enquête.",
        'color_scale':  ["#ffd7fe", "#e37eff", "#ff9ad2", "#ff74dc", "#FF4AE4", "#F320A9", "#90006c", "#700067", "#540034"]
    },
    'Community_Safety': {
        'name': "Community Safety 2020-2022",
        'description': "Proportion de femmes qui se sentent en sécurité lorsqu'elles marchent seules la nuit (Gallup World Poll).",
        'color_scale': ["#540034", "#900084", "#ff04c0", "#FF49BF", "#FF6CE9", "#ff8ee3", "#ffd1ea", "#fec8f9", "#ffd7fe"]
    },
    'Political_Violence': {
        'name': "Political Violence 2022",
        'description': "événements de violence contre des civils dans lesquels les femmes et/ou les filles sont la « cible » de cette violence. Elles sont considérées comme la cible lorsque les victimes de l’événement sont exclusivement des femmes/filles, lorsque la majorité des victimes sont des femmes/filles, ou lorsque la cible principale était une femme/fille. Cet indicateur est exprimé en nombre d’événements pour 100 000 femmes. Selon ACLED, 2023.",
        'color_scale':  ["#ffd7fe", "#e37eff", "#ff9ad2", "#ff74dc", "#FF4AE4", "#F320A9", "#90006c", "#700067", "#540034"]
    },
    'Proximity_Conflict': {
        'name': "Proximity to Armed Conflict 2021-2022",
        'description': "part de la population féminine ayant vécu à moins de 50 kilomètres d’un événement de conflit armé au moins une fois au cours de la période 2021‑2022.",
        'color_scale': ["#ffd7fe", "#e37eff", "#ff9ad2", "#ff74dc", "#FF4AE4", "#F320A9", "#90006c", "#700067", "#540034"]
    },
}

# =========================
# Sidebar
# =========================

if page == "Carte mondiale":
    st.sidebar.header("Filtres")

    available_vars = [v for v in variables_info.keys() if v in df.columns and v != "WPS"]
    if not available_vars:
        st.error("Aucune des variables attendues n'est présente dans le fichier.")
        st.stop()

    selected_var = st.sidebar.selectbox("Choisir un indicateur :", available_vars)

    region_options = ['Monde entier']
    if 'Region' in df.columns:
        region_options += sorted(df['Region'].dropna().unique().tolist())
    selected_region = st.sidebar.selectbox("Choisir une région :", region_options)

    rank_type = st.sidebar.selectbox("Afficher :", ["Meilleurs pays", "Pires pays"])

    # =========================
    # Carte
    # =========================
    if selected_var != "WPS":
        st.markdown("<h1 style='color:#8B0000; font-family:Times New Roman;'>Carte mondiale - Women, Peace and Security (WPS) - Dimension de la sécurité.</h1>", unsafe_allow_html=True)
        st.subheader(f"{variables_info[selected_var]['name']}")

        continuous_palette = px.colors.sequential.Plasma
        color_scale = variables_info[selected_var]['color_scale']
        fig_map = px.choropleth(
            df,
            locations="Country",
            locationmode="country names",
            color=selected_var,
            hover_name="Country",
            color_continuous_scale=color_scale,
            title=""
        )
        fig_map.update_layout(
            paper_bgcolor="#E37EFF",
            plot_bgcolor="#90e5ff",
            height=500,
            margin=dict(l=50, r=0, t=0, b=0)
        )
        fig_map.update_geos(bgcolor="#ECFFFF")
        
        
        st.plotly_chart(fig_map, use_container_width=True)
        

    # =========================
    # Description
    # =========================
    st.markdown(f"**Description :** {variables_info[selected_var]['description']}")

    # =========================
    # Classement - Graphique en barres
    # =========================
    st.subheader(f"Classement des pays - {selected_var} ({selected_region})")

    top_vars = ['Community_Safety', 'WPS']
    bottom_vars = ['Proximity_Conflict', 'Intimate_Partner_Violence', 'Political_Violence']

    if selected_region != 'Monde entier':
        df_filtered = df[df['Region'] == selected_region].copy()
    else:
        df_filtered = df.copy()

    df_filtered = df_filtered[['Country', selected_var]].dropna(subset=[selected_var])

    if selected_var in top_vars:
        if rank_type == "Meilleurs pays":
            df_rank = df_filtered.sort_values(by=selected_var, ascending=False).head(10)
            subtitle_text = f"Top 10 pays avec le score le plus élevé pour {selected_var}"
        else:
            df_rank = df_filtered.sort_values(by=selected_var, ascending=True).head(10)
            subtitle_text = f"Pires pays (score le plus faible) pour {selected_var}"
    elif selected_var in bottom_vars:
        if rank_type == "Meilleurs pays":
            df_rank = df_filtered.sort_values(by=selected_var, ascending=True).head(10)
            subtitle_text = f"Top 10 pays (score le plus faible) pour {selected_var}"
        else:
            df_rank = df_filtered.sort_values(by=selected_var, ascending=False).head(10)
            subtitle_text = f"Pires pays (score le plus élevé) pour {selected_var}"
    else:
        df_rank = df_filtered.sort_values(by=selected_var, ascending=False).head(10)
        subtitle_text = f"Top 10 pays pour {selected_var}"

    st.markdown(f"**{subtitle_text}**")

    if df_rank.empty:
        st.info("Aucune donnée disponible pour ce filtre.")
    else:
        df_rank = df_rank.sort_values(by=selected_var, ascending=True)

        fig_bar = px.bar(
            df_rank,
            x=selected_var,
            y='Country',
            orientation='h',
            text=selected_var,
            height=500,
            labels={selected_var: variables_info[selected_var]['name'], 'Country': 'Pays'},
            opacity=0.85
        )

        # Couleur uniforme des barres (dark pink) et texte sur les barres
        fig_bar.update_traces(
            marker_color="#440063",
            texttemplate='%{text:.2f}',
            textposition='outside',
            textfont=dict(family="Times New Roman", size=14, color="#0b0b0b")
        )

        # Mise en page générale et polices
        fig_bar.update_layout(
            font=dict(family="Times New Roman", size=14, color="#0b0b0b"),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=120, r=20, t=40, b=100),
            yaxis=dict(
                title=dict(text="Pays", standoff=10, font=dict(family="Times New Roman", size=14, color="#0b0b0b")),
                tickfont=dict(family="Times New Roman", size=13, color="#0b0b0b"),
                tickangle=-45,
                showgrid=True
            ),
            xaxis=dict(
                title=dict(font=dict(family="Times New Roman", size=14, color="#0b0b0b")),
                tickangle=0,
                tickfont=dict(family="Times New Roman", size=13, color="#0b0b0b"),
                automargin=True,
                showgrid=True
            )
        )

        st.plotly_chart(fig_bar, use_container_width=True)

# =========================
# PAGE 3 : Corrélation WPS-GDP
# =========================
if page == "Corrélation WPS-GDP":
    st.markdown("<h1 style='color:#8B0000; font-family:Times New Roman;'>Corrélation entre WPS et PIB réel par habitant (2023)</h1>", unsafe_allow_html=True)
    import os
    wps_gdp_path = os.path.join("data", "wps_gdp.csv")
    df_scatter = pd.read_csv(wps_gdp_path)
    # Détection automatique des colonnes
    gdp_col = None
    for col in df_scatter.columns:
        if col == "2023":
            gdp_col = col
            break
    wps_col = None
    for col in df_scatter.columns:
        if "wps" in col.lower():
            wps_col = col
            break
    if gdp_col is None or wps_col is None:
        st.error("Colonnes nécessaires non trouvées dans wps_gdp.csv.")
    else:
        # Convert columns to numeric and drop rows with NaN
        df_scatter[wps_col] = pd.to_numeric(df_scatter[wps_col], errors='coerce')
        df_scatter[gdp_col] = pd.to_numeric(df_scatter[gdp_col], errors='coerce')
        df_scatter_clean = df_scatter.dropna(subset=[wps_col, gdp_col])

        fig_scatter = px.scatter(
            df_scatter_clean,
            x=wps_col,
            y=gdp_col,
            hover_name="Country",
            labels={wps_col: "Indice WPS 2023", gdp_col: "PIB réel par habitant 2023 (US$)", "Country": "Pays"},
            title="Corrélation WPS vs PIB réel par habitant par pays (2023)",
            height=600,
            trendline="lowess"
        )
        fig_scatter.update_traces(marker=dict(size=12, color="#6c00a2", line=dict(width=1, color='DarkSlateGrey')))
        # Set LOWESS curve color to pink
        for trace in fig_scatter.data:
            if trace.mode == "lines":
                trace.line.color = "#ff69b4"  # pink
                trace.line.width = 4
                trace.name = "Courbe LOWESS"
        fig_scatter.update_layout(
            font=dict(family="Times New Roman", size=18, color="#0b0b0b"),
            xaxis=dict(
                title=dict(font=dict(size=20, color="#0b0b0b")),
                tickfont=dict(size=16, color="#0b0b0b")
            ),
            yaxis=dict(
                title=dict(font=dict(size=20, color="#0b0b0b")),
                tickfont=dict(size=16, color="#0b0b0b")
            ),
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=40, r=20, t=40, b=60)
        )
        # Calculer le coefficient de corrélation
        import numpy as np
        corr_coef = np.corrcoef(df_scatter_clean[wps_col], df_scatter_clean[gdp_col])[0, 1]
        st.markdown(f"**Coefficient de corrélation (Pearson) :** {corr_coef:.3f}")
        st.plotly_chart(fig_scatter, use_container_width=True)

# =========================
# PAGE 4 : Témoins (Formulaire de témoignage)
# =========================
if page == "Témoins":
    st.markdown("<h1 style='color:#8B0000; font-family:Times New Roman;'>Formulaire Témoins</h1>", unsafe_allow_html=True)
    st.markdown("#### I. Informations générales")
    lieu_type = st.multiselect(
        "Type de lieu concerné :",
        ["Pays", "Université / établissement d’enseignement supérieur", "Entreprise / organisation"]
    )
    nom_lieu = st.text_input("Nom du lieu (champ texte libre)", help="Exemple : Égypte, Université de Paris 1 Panthéon-Sorbonne, BNP Paribas")
    ville_region = st.text_input("Ville / Région (si applicable)")
    annee_exp = st.selectbox("Année de l’expérience :", list(range(2000, 2026)))
    duree_sejour = st.radio(
        "Durée du séjour / emploi / études :",
        ["Moins d’un mois", "1–6 mois", "6–12 mois", "Plus d’un an"]
    )

    st.markdown("#### II. Profil de la participante")
    age_approx = st.radio(
        "Âge approximatif au moment de l’expérience :",
        ["Moins de 18 ans", "18–25 ans", "26–35 ans", "36–45 ans", "46 ans et plus"]
    )
    nationalite = st.text_input("Nationalité (optionnel)")
    occupation = st.radio(
        "Occupation principale durant l’expérience :",
        ["Étudiante", "Employée / stagiaire", "Touriste", "Résidente / autre"]
    )
    anonymat = st.radio(
        "Souhaitez-vous rester anonyme ?",
        ["Oui (aucune donnée personnelle ne sera publiée)", "Non (vous acceptez d’être contactée ou citée)"]
    )

    st.markdown("#### III. Évaluation de l’expérience")
    eval_globale = st.slider("Comment évalueriez-vous globalement votre expérience ?", 1, 5)
    securite = st.slider("Vous êtes-vous sentie en sécurité ?", 1, 5)
    discrimination = st.radio(
        "Avez-vous observé ou subi des discriminations fondées sur le genre ?",
        ["Oui", "Non", "Préfère ne pas répondre"]
    )
    harcelement = st.radio(
        "Avez-vous constaté un harcèlement sexuel ou verbal ?",
        ["Oui, personnellement", "Oui, envers d’autres femmes", "Non"]
    )
    egalite = st.slider("Comment évaluez-vous l’égalité hommes-femmes dans cet environnement ?", 1, 5)
    opportunites = st.slider("Comment évaluez-vous l’accès aux opportunités pour les femmes ?", 1, 5)
    protection = st.slider("Diriez-vous que les lois, politiques ou comportements locaux protègent efficacement les femmes ?", 1, 5)

    st.markdown("#### IV. Témoignage libre")
    experience_libre = st.text_area("Décrivez votre expérience.")
    aspects_pos = st.text_area("Quels ont été les aspects positifs ?")
    aspects_neg = st.text_area("Quels ont été les aspects négatifs ou les difficultés rencontrées ?")
    soutien = st.text_area("Avez-vous ressenti un soutien institutionnel ou social ? (université, employeur, autorités locales, ONG, etc.)")
    conseil = st.text_area("Que recommanderiez-vous à une femme souhaitant aller dans le même lieu ?")
    message = st.text_area("Souhaitez-vous ajouter un message, un conseil ou un avertissement ?")

    st.markdown("#### V. Consentement et partage")
    consentement = st.radio(
        "Acceptez-vous que votre témoignage soit publié anonymement sur la plateforme ?",
        ["Oui", "Non"]
    )
    contact_recherche = st.radio(
        "Souhaitez-vous être contactée pour d’éventuelles recherches ou suivis ?",
        ["Non", "Oui, voici mon email :"]
    )
    email = ""
    if contact_recherche == "Oui, voici mon email :":
        email = st.text_input("Email (optionnel)")

    if st.button("Envoyer le témoignage"):
        import csv
        import os
        temoignage = {
            "Type de lieu": ", ".join(lieu_type),
            "Nom du lieu": nom_lieu,
            "Ville/Région": ville_region,
            "Année": annee_exp,
            "Durée": duree_sejour,
            "Âge": age_approx,
            "Nationalité": nationalite,
            "Occupation": occupation,
            "Anonymat": anonymat,
            "Éval globale": eval_globale,
            "Sécurité": securite,
            "Discrimination": discrimination,
            "Harcèlement": harcelement,
            "Égalité": egalite,
            "Opportunités": opportunites,
            "Protection": protection,
            "Expérience": experience_libre,
            "Aspects positifs": aspects_pos,
            "Aspects négatifs": aspects_neg,
            "Soutien": soutien,
            "Conseil": conseil,
            "Message": message,
            "Consentement publication": consentement,
            "Contact recherche": contact_recherche,
            "Email": email
        }
        file_path = os.path.join("data", "temoignages.csv")
        file_exists = os.path.isfile(file_path)
        with open(file_path, "a", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=temoignage.keys())
            if not file_exists:
                writer.writeheader()
            writer.writerow(temoignage)
        st.success("Merci pour votre témoignage ! Il a bien été enregistré.")

# =========================
# PAGE 5 : Témoignages publiés
# =========================
if page == "Témoignages publiés":
    st.markdown("<h1 style='color:#8B0000; font-family:Times New Roman;'>Témoignages des participantes</h1>", unsafe_allow_html=True)
    import os
    import pandas as pd
    temoignage_path = os.path.join("data", "temoignages.csv")
    if not os.path.isfile(temoignage_path):
        st.info("Aucun témoignage n'a encore été publié.")
    else:
        df_temoins = pd.read_csv(temoignage_path)
        st.markdown("### Témoignages anonymes (affichés comme des avis Google)")
        for idx, row in df_temoins.iterrows():
            st.markdown("---")
            st.markdown(f"**Lieu :** {row.get('Nom du lieu', '')} ({row.get('Type de lieu', '')})")
            st.markdown(f"**Année :** {row.get('Année', '')} &nbsp;&nbsp; **Durée :** {row.get('Durée', '')}")
            st.markdown(f"**Profil :** {row.get('Occupation', '')}, {row.get('Âge', '')}, {row.get('Nationalité', '')}")
            st.markdown(f"**Évaluation globale :** {'⭐'*int(row.get('Éval globale', 0))} ({row.get('Éval globale', '')}/5)")
            st.markdown(f"**Sécurité :** {row.get('Sécurité', '')}/5 &nbsp;&nbsp; **Égalité :** {row.get('Égalité', '')}/5 &nbsp;&nbsp; **Opportunités :** {row.get('Opportunités', '')}/5")
            st.markdown(f"**Discrimination :** {row.get('Discrimination', '')} &nbsp;&nbsp; **Harcèlement :** {row.get('Harcèlement', '')}")
            st.markdown(f"**Expérience :**<br>{row.get('Expérience', '')}", unsafe_allow_html=True)
            if row.get("Aspects positifs", ""):
                st.markdown(f"<span style='color:pink'><b>Aspects positifs :</b> {row.get('Aspects positifs', '')}</span>", unsafe_allow_html=True)
            if row.get("Aspects négatifs", ""):
                st.markdown(f"<span style='color:purple'><b>Aspects négatifs :</b> {row.get('Aspects négatifs', '')}</span>", unsafe_allow_html=True)
            if row.get("Soutien", ""):
                st.markdown(f"**Soutien institutionnel/social :** {row.get('Soutien', '')}")
            if row.get("Conseil", ""):
                st.markdown(f"**Conseil pour les futures participantes :** {row.get('Conseil', '')}")
            if row.get("Message", ""):
                st.markdown(f"**Message/avertissement :** {row.get('Message', '')}")
            st.markdown(f"<i>Consentement publication : {row.get('Consentement publication', '')}</i>", unsafe_allow_html=True)