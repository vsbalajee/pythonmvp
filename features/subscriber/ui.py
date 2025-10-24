import streamlit as st
from db.repositories.subscriber_repository import SubscriberRepository
from features.subscriber.service import SubscriberService


def render_subscriber():
    st.title("Subscriber Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All Subscribers")

    service = SubscriberService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New Subscriber")

    with st.form("create_subscriber"):
        email = st.text_input("Email")

        submitted = st.form_submit_button("Create")

        if submitted:
            service = SubscriberService()
            data = {}
            data["email"] = email

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("Subscriber Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = SubscriberService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
