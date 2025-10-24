import streamlit as st


class Navigation:
    def __init__(self, navigate_fn):
        self.navigate = navigate_fn

    def render(self):
        st.sidebar.title("Navigation")

        if st.sidebar.button("🏠 Home", use_container_width=True):
            self.navigate("home")

        st.sidebar.divider()

        if st.sidebar.button("📋 Service", use_container_width=True):
            self.navigate("service")

        if st.sidebar.button("📋 CaseStudy", use_container_width=True):
            self.navigate("casestudy")

        if st.sidebar.button("📋 BlogPost", use_container_width=True):
            self.navigate("blogpost")

        if st.sidebar.button("📋 Advisory", use_container_width=True):
            self.navigate("advisory")

        if st.sidebar.button("📋 AssetDownload", use_container_width=True):
            self.navigate("assetdownload")

        if st.sidebar.button("📋 Lead", use_container_width=True):
            self.navigate("lead")

        if st.sidebar.button("📋 TeamMember", use_container_width=True):
            self.navigate("teammember")

        if st.sidebar.button("📋 Testimonial", use_container_width=True):
            self.navigate("testimonial")

        if st.sidebar.button("📋 Subscriber", use_container_width=True):
            self.navigate("subscriber")
