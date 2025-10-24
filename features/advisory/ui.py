import streamlit as st
from db.repositories.advisory_repository import AdvisoryRepository
from features.advisory.service import AdvisoryService


def render_advisory():
    st.title("Advisory Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All Advisorys")

    service = AdvisoryService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New Advisory")

    with st.form("create_advisory"):
        title = st.text_input("Title *")
        severity = st.selectbox("Severity", options=['low', 'medium', 'high', 'critical'])
        cve = st.text_input("Cve")
        content = st.text_area("Content *")
        status = st.selectbox("Status", options=['draft', 'review', 'published', 'archived'])

        submitted = st.form_submit_button("Create")

        if submitted:
            service = AdvisoryService()
            data = {}
            data["title"] = title
            data["severity"] = severity
            data["cve"] = cve
            data["content"] = content
            data["status"] = status

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("Advisory Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = AdvisoryService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
