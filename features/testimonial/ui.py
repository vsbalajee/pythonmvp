import streamlit as st
from db.repositories.testimonial_repository import TestimonialRepository
from features.testimonial.service import TestimonialService


def render_testimonial():
    st.title("Testimonial Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All Testimonials")

    service = TestimonialService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New Testimonial")

    with st.form("create_testimonial"):
        client_name = st.text_input("Client Name *")
        quote = st.text_input("Quote *")
        rating = st.number_input("Rating", value=0)

        submitted = st.form_submit_button("Create")

        if submitted:
            service = TestimonialService()
            data = {}
            data["client_name"] = client_name
            data["quote"] = quote
            data["rating"] = rating

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("Testimonial Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = TestimonialService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
