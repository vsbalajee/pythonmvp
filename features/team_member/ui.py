import streamlit as st
from db.repositories.team_member_repository import TeamMemberRepository
from features.team_member.service import TeamMemberService


def render_team_member():
    st.title("TeamMember Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All TeamMembers")

    service = TeamMemberService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New TeamMember")

    with st.form("create_team_member"):
        name = st.text_input("Name *")
        designation = st.text_input("Designation *")
        bio = st.text_input("Bio")
        photo_url = st.text_input("Photo Url")

        submitted = st.form_submit_button("Create")

        if submitted:
            service = TeamMemberService()
            data = {}
            data["name"] = name
            data["designation"] = designation
            data["bio"] = bio
            data["photo_url"] = photo_url

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("TeamMember Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = TeamMemberService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
