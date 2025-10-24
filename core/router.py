import streamlit as st
from ui.navigation import Navigation


class Router:
    def __init__(self):
        self.current_route = st.session_state.get("route", "home")
        self.navigation = Navigation(self.navigate)

    def navigate(self, route: str):
        st.session_state["route"] = route
        st.rerun()

    def render(self):
        # Render navigation sidebar
        self.navigation.render()

        route = st.session_state.get("route", "home")

        if route == "home":
            self._render_home()
        elif route == "service":
            from features.service.ui import render_service
            render_service()
        elif route == "casestudy":
            from features.case_study.ui import render_case_study
            render_case_study()
        elif route == "blogpost":
            from features.blog_post.ui import render_blog_post
            render_blog_post()
        elif route == "advisory":
            from features.advisory.ui import render_advisory
            render_advisory()
        elif route == "assetdownload":
            from features.asset_download.ui import render_asset_download
            render_asset_download()
        elif route == "lead":
            from features.lead.ui import render_lead
            render_lead()
        elif route == "teammember":
            from features.team_member.ui import render_team_member
            render_team_member()
        elif route == "testimonial":
            from features.testimonial.ui import render_testimonial
            render_testimonial()
        elif route == "subscriber":
            from features.subscriber.ui import render_subscriber
            render_subscriber()
        else:
            st.error(f"Unknown route: {route}")

    def _render_home(self):
        from ui.layout import render_header, render_footer

        render_header()

        st.title("Welcome")
        st.write("Navigate using the sidebar")

        render_footer()


def _to_snake_case(name: str) -> str:
    import re
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
