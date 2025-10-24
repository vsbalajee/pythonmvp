from faker import Faker
from db.repositories.service_repository import ServiceRepository
from db.repositories.case_study_repository import CaseStudyRepository
from db.repositories.blog_post_repository import BlogPostRepository
from db.repositories.advisory_repository import AdvisoryRepository
from db.repositories.asset_download_repository import AssetDownloadRepository
from db.repositories.lead_repository import LeadRepository
from db.repositories.team_member_repository import TeamMemberRepository
from db.repositories.testimonial_repository import TestimonialRepository
from db.repositories.subscriber_repository import SubscriberRepository


def seed_data():
    fake = Faker()
    Faker.seed(12345)

    print("Starting data seeding...")

    # Seed Service
    service_repo = ServiceRepository()
    for i in range(8):
        data = {}
        data["title"] = fake.word() + str(i)
        data["slug"] = fake.word() + str(i)
        data["summary"] = fake.word() + str(i)
        data["category"] = fake.random_element(['assessment', 'consulting', 'training', 'managed_security', 'incident_response'])
        data["featured"] = fake.boolean()
        service_repo.create(data)
        print(f"Created Service {i+1}")

    # Seed CaseStudy
    case_study_repo = CaseStudyRepository()
    for i in range(6):
        data = {}
        data["title"] = fake.word() + str(i)
        data["client_name"] = fake.word() + str(i)
        data["industry"] = fake.word() + str(i)
        data["summary"] = fake.word() + str(i)
        data["content"] = fake.text()
        data["published"] = fake.boolean()
        case_study_repo.create(data)
        print(f"Created CaseStudy {i+1}")

    # Seed BlogPost
    blog_post_repo = BlogPostRepository()
    for i in range(10):
        data = {}
        data["title"] = fake.word() + str(i)
        data["slug"] = fake.word() + str(i)
        data["excerpt"] = fake.word() + str(i)
        data["content"] = fake.text()
        data["tags"] = fake.word() + str(i)
        data["status"] = fake.random_element(['draft', 'review', 'published', 'archived'])
        blog_post_repo.create(data)
        print(f"Created BlogPost {i+1}")

    # Seed Advisory
    advisory_repo = AdvisoryRepository()
    for i in range(5):
        data = {}
        data["title"] = fake.word() + str(i)
        data["severity"] = fake.random_element(['low', 'medium', 'high', 'critical'])
        data["cve"] = fake.word() + str(i)
        data["content"] = fake.text()
        data["status"] = fake.random_element(['draft', 'review', 'published', 'archived'])
        advisory_repo.create(data)
        print(f"Created Advisory {i+1}")

    # Seed AssetDownload
    asset_download_repo = AssetDownloadRepository()
    for i in range(4):
        data = {}
        data["title"] = fake.word() + str(i)
        data["asset_type"] = fake.random_element(['whitepaper', 'ebook', 'checklist', 'report'])
        data["file_url"] = fake.word() + str(i)
        data["requires_email"] = fake.boolean()
        asset_download_repo.create(data)
        print(f"Created AssetDownload {i+1}")

    # Seed Lead
    lead_repo = LeadRepository()
    for i in range(15):
        data = {}
        data["full_name"] = fake.word() + str(i)
        data["email"] = fake.email()
        data["phone"] = fake.word() + str(i)
        data["source"] = fake.random_element(['contact_form', 'download', 'newsletter', 'webinar', 'other'])
        data["status"] = fake.random_element(['new', 'qualified', 'scheduled', 'won', 'lost'])
        data["notes"] = fake.word() + str(i)
        lead_repo.create(data)
        print(f"Created Lead {i+1}")

    # Seed TeamMember
    team_member_repo = TeamMemberRepository()
    for i in range(5):
        data = {}
        data["name"] = fake.word() + str(i)
        data["designation"] = fake.word() + str(i)
        data["bio"] = fake.word() + str(i)
        data["photo_url"] = fake.word() + str(i)
        team_member_repo.create(data)
        print(f"Created TeamMember {i+1}")

    # Seed Testimonial
    testimonial_repo = TestimonialRepository()
    for i in range(5):
        data = {}
        data["client_name"] = fake.word() + str(i)
        data["quote"] = fake.word() + str(i)
        data["rating"] = fake.random_int(1, 100)
        testimonial_repo.create(data)
        print(f"Created Testimonial {i+1}")

    # Seed Subscriber
    subscriber_repo = SubscriberRepository()
    for i in range(20):
        data = {}
        data["email"] = fake.email()
        subscriber_repo.create(data)
        print(f"Created Subscriber {i+1}")

    print("Data seeding complete!")


if __name__ == "__main__":
    seed_data()
