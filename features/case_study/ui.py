import streamlit as st
from db.repositories.case_study_repository import CaseStudyRepository
from features.case_study.service import CaseStudyService


def render_case_study():
    st.title("CaseStudy Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All CaseStudys")

    service = CaseStudyService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New CaseStudy")

    with st.form("create_case_study"):
        title = st.text_input("Title *")
        client_name = st.text_input("Client Name *")
        industry = st.text_input("Industry *")
        summary = st.text_input("Summary *")
        content = st.text_area("Content *")
        published = st.checkbox("Published")

        submitted = st.form_submit_button("Create")

        if submitted:
            service = CaseStudyService()
            data = {}
            data["title"] = title
            data["client_name"] = client_name
            data["industry"] = industry
            data["summary"] = summary
            data["content"] = content
            data["published"] = published

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("CaseStudy Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = CaseStudyService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
