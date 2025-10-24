import streamlit as st
from db.repositories.blog_post_repository import BlogPostRepository
from features.blog_post.service import BlogPostService


def render_blog_post():
    st.title("BlogPost Management")

    tab1, tab2, tab3 = st.tabs(["List", "Create", "Details"])

    with tab1:
        _render_list()

    with tab2:
        _render_create()

    with tab3:
        _render_details()


def _render_list():
    st.subheader("All BlogPosts")

    service = BlogPostService()
    items = service.get_all()

    if not items:
        st.info("No items found")
        return

    for item in items:
        with st.expander(f"{item.id}"):
            st.json(item.__dict__)


def _render_create():
    st.subheader("Create New BlogPost")

    with st.form("create_blog_post"):
        title = st.text_input("Title *")
        slug = st.text_input("Slug *")
        excerpt = st.text_input("Excerpt *")
        content = st.text_area("Content *")
        tags = st.text_input("Tags")
        status = st.selectbox("Status", options=['draft', 'review', 'published', 'archived'])

        submitted = st.form_submit_button("Create")

        if submitted:
            service = BlogPostService()
            data = {}
            data["title"] = title
            data["slug"] = slug
            data["excerpt"] = excerpt
            data["content"] = content
            data["tags"] = tags
            data["status"] = status

            result = service.create(data)

            if result:
                st.success("Created successfully!")
                st.rerun()
            else:
                st.error("Failed to create")


def _render_details():
    st.subheader("BlogPost Details")

    item_id = st.text_input("Enter ID")

    if item_id:
        service = BlogPostService()
        item = service.get_by_id(item_id)

        if item:
            st.json(item.__dict__)
        else:
            st.warning("Not found")
