import streamlit as st
from db.repositories.service_repository import ServiceRepository
from features.service.service import ServiceService


def render_service():
    st.title("Service Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All Services")

    service = ServiceService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New Service")

    with st.form("create_service"):
        title = st.text_input("Title *")
        slug = st.text_input("Slug *")
        summary = st.text_input("Summary *")
        category = st.selectbox("Category", options=['assessment', 'consulting', 'training', 'managed_security', 'incident_response'])
        featured = st.checkbox("Featured")

        submitted = st.form_submit_button("Create")

        if submitted:
            service = ServiceService()
            data = {}
            data["title"] = title
            data["slug"] = slug
            data["summary"] = summary
            data["category"] = category
            data["featured"] = featured

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("Service Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = ServiceService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
