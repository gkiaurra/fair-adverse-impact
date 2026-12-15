import streamlit as st


dashboard_page = st.Page(
    "pages/1_Dashboard.py",
    title="Dashboard",
    icon=":material/dashboard:",
    default=True,
)
resources_page = st.Page(
    "pages/2_Resources.py",
    title="Resources",
    icon=":material/link:",
)
how_to_page = st.Page(
    "pages/3_How-to_guide.py",
    title="How-to guide",
    icon=":material/menu_book:",
)

page = st.navigation(
    {
        "Dashboard": [dashboard_page],
        "Resources": [resources_page, how_to_page],
    },
    position="sidebar",
    expanded=True,
)
page.run()
