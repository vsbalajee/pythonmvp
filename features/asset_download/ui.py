import streamlit as st
from db.repositories.asset_download_repository import AssetDownloadRepository
from features.asset_download.service import AssetDownloadService


def render_asset_download():
    st.title("AssetDownload Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All AssetDownloads")

    service = AssetDownloadService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New AssetDownload")

    with st.form("create_asset_download"):
        title = st.text_input("Title *")
        asset_type = st.selectbox("Asset Type", options=['whitepaper', 'ebook', 'checklist', 'report'])
        file_url = st.text_input("File Url *")
        requires_email = st.checkbox("Requires Email")

        submitted = st.form_submit_button("Create")

        if submitted:
            service = AssetDownloadService()
            data = {}
            data["title"] = title
            data["asset_type"] = asset_type
            data["file_url"] = file_url
            data["requires_email"] = requires_email

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("AssetDownload Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = AssetDownloadService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
