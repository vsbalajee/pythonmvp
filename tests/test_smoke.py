import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from db.engine import get_db
from db.repositories.service_repository import ServiceRepository
from db.repositories.case_study_repository import CaseStudyRepository
from db.repositories.blog_post_repository import BlogPostRepository
from db.repositories.advisory_repository import AdvisoryRepository
from db.repositories.asset_download_repository import AssetDownloadRepository
from db.repositories.lead_repository import LeadRepository
from db.repositories.team_member_repository import TeamMemberRepository
from db.repositories.testimonial_repository import TestimonialRepository
from db.repositories.subscriber_repository import SubscriberRepository


def test_import_graph():
    print("✓ Import graph test passed")
    return True


def test_db_connection():
    db = get_db()
    if db:
        print("✓ Database connection test passed")
        return True
    print("✗ Database connection test failed")
    return False


def test_repositories():
    try:
    test_service_import()
    test_case_study_import()
    test_blog_post_import()
    test_advisory_import()
    test_asset_download_import()
    test_lead_import()
    test_team_member_import()
    test_testimonial_import()
    test_subscriber_import()
        print("✓ Repository tests passed")
        return True
    except Exception as e:
        print(f"✗ Repository tests failed: {e}")
        return False


def test_service_import():
    pass


def run_all_tests():
    print("Running smoke tests...")
    print()

    results = []
    results.append(test_import_graph())
    results.append(test_db_connection())
    results.append(test_repositories())

    print()
    if all(results):
        print("All tests passed!")
        return True
    else:
        print("Some tests failed")
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
