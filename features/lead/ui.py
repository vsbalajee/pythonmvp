import streamlit as st
from db.repositories.lead_repository import LeadRepository
from features.lead.service import LeadService


def render_lead():
    st.title("Lead Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All Leads")

    service = LeadService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New Lead")

    with st.form("create_lead"):
        full_name = st.text_input("Full Name *")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        source = st.selectbox("Source", options=['contact_form', 'download', 'newsletter', 'webinar', 'other'])
        status = st.selectbox("Status", options=['new', 'qualified', 'scheduled', 'won', 'lost'])
        notes = st.text_input("Notes")

        submitted = st.form_submit_button("Create")

        if submitted:
            service = LeadService()
            data = {}
            data["full_name"] = full_name
            data["email"] = email
            data["phone"] = phone
            data["source"] = source
            data["status"] = status
            data["notes"] = notes

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("Lead Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = LeadService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
