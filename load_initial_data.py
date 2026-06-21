import os
import sys
import datetime
from django.utils import timezone

def load_data():
    # Setup Django environment
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'zars_it.settings')
    import django
    django.setup()

    # Import models
    from core.models import SiteSetting, TeamMember, Testimonial, FAQ, SEOSetting, PricingPackage
    from services.models import Service, ServiceFeature
    from blog.models import BlogCategory, BlogPost
    from portfolio.models import Project
    from media_gallery.models import MediaImage

    print("Starting data seeding process...")

    # 1. Site Settings
    if not SiteSetting.objects.exists():
        SiteSetting.objects.create(
            company_name="Zars IT",
            tagline="Smart Digital Solutions for Business Growth",
            about_company="Zars IT is a professional technology and business support company providing full-stack web development, creative graphic design, and US tax return services. We help businesses build their online presence, improve their brand identity, and manage important financial documentation with confidence.\n\nWe pride ourselves on delivering high-performance, scalable web systems, striking visual branding, and professional IRS-compliant tax services for local and international clients.",
            mission="To deliver outstanding engineering, artistic design, and certified consulting that helps our clients build trust and achieve growth.",
            vision="To become a globally recognized leader in technology, creative branding, and compliance support for scaling businesses.",
            contact_email="info@zarsit.com",
            phone_number="+1 (317) 363-5624",
            whatsapp_number="13173635624",
            office_address="8845 Providence Dr, Fishers, IN 46038",
            business_hours="Mon - Fri: 9:00 AM - 6:00 PM EST",
            map_title="Zars IT Fishers Office",
            map_embed_url="https://www.google.com/maps?q=8845%20Providence%20Dr%2C%20Fishers%2C%20IN%2046038&output=embed",
            map_link_url="https://www.google.com/maps/search/?api=1&query=8845%20Providence%20Dr%2C%20Fishers%2C%20IN%2046038",
            facebook_url="https://facebook.com/zarsit",
            twitter_url="https://twitter.com/zarsit",
            linkedin_url="https://linkedin.com/company/zarsit",
            instagram_url="https://instagram.com/zarsit",
            footer_text="(c) 2026 Zars IT. All rights reserved.",
            hero_title="Smart Digital Solutions for Business Growth",
            hero_subtitle="We provide high-performance full-stack web development, creative branding and design, and expert US tax return solutions.",
            hero_bg_image="site/hero_bg.png",
            about_image="site/about_workspace.png",
            is_active=True
        )
        print("[OK] Site Settings created.")
    else:
        print("- Site Settings already exist.")

    # 2. Services
    web_svc, created = Service.objects.get_or_create(
        slug="web-development",
        defaults={
            "title": "Full Stack Web Development",
            "icon": "bi-code-slash",
            "image": "services/web_development.png",
            "short_description": "Custom web applications, APIs, and portals built using modern frameworks like Django, React, and MySQL.",
            "full_description": "We design, build, and deploy custom web systems tailored to your specific operations. From single-page apps to enterprise business portals, our full-stack engineering team ensures high performance, web security, and responsive databases.",
            "technologies_used": "Python, Django, React, Vue, HTML5, CSS3, MySQL, AWS",
            "starting_price": 1499.00,
            "category": "web_dev",
            "display_order": 1,
            "is_active": True
        }
    )
    if created:
        ServiceFeature.objects.create(service=web_svc, feature_text="Custom API & Database Architecture", display_order=1)
        ServiceFeature.objects.create(service=web_svc, feature_text="Fully Responsive Grid Frontends", display_order=2)
        ServiceFeature.objects.create(service=web_svc, feature_text="Secure Administrative CMS Panels", display_order=3)
        ServiceFeature.objects.create(service=web_svc, feature_text="1 Month Free Post-Launch Support", display_order=4)
        print("[OK] Service: Web Development created.")

    design_svc, created = Service.objects.get_or_create(
        slug="graphic-design",
        defaults={
            "title": "Graphic Design Services",
            "icon": "bi-palette",
            "image": "services/graphic_design.png",
            "short_description": "Creative branding, corporate logos, UI/UX screen mockups, and professional visual identity kits.",
            "full_description": "Establish a striking visual presence in the market. We craft bespoke logos, user interfaces, branding guidelines, social media visual sets, and print-ready files that tell your unique brand story.",
            "technologies_used": "Figma, Adobe Photoshop, Illustrator, InDesign",
            "starting_price": 499.00,
            "category": "design",
            "display_order": 2,
            "is_active": True
        }
    )
    if created:
        ServiceFeature.objects.create(service=design_svc, feature_text="Custom Typography & Logo Kits", display_order=1)
        ServiceFeature.objects.create(service=design_svc, feature_text="Figma UI/UX Prototypes & Wireframes", display_order=2)
        ServiceFeature.objects.create(service=design_svc, feature_text="Corporate Brand Guidelines Assets", display_order=3)
        ServiceFeature.objects.create(service=design_svc, feature_text="Social Media Design Mockups", display_order=4)
        print("[OK] Service: Graphic Design created.")

    tax_svc, created = Service.objects.get_or_create(
        slug="us-tax-returns",
        defaults={
            "title": "US Tax Return Services",
            "icon": "bi-calculator",
            "image": "services/us_tax_returns.png",
            "short_description": "Certified US tax return preparation, corporate filings, and IRS compliance audits for individuals and companies.",
            "full_description": "Avoid costly penalties and file taxes with confidence. We prepare and file federal and state tax returns for US individuals, partnerships, local businesses, and non-resident LLC owners globally.",
            "technologies_used": "IRS e-file, Quickbooks, Excel",
            "starting_price": 199.00,
            "category": "tax",
            "display_order": 3,
            "is_active": True
        }
    )
    if created:
        ServiceFeature.objects.create(service=tax_svc, feature_text="Form 1040 / 1040-NR Individual Preparation", display_order=1)
        ServiceFeature.objects.create(service=tax_svc, feature_text="Form 1120 / 1120-S Corporate Filings", display_order=2)
        ServiceFeature.objects.create(service=tax_svc, feature_text="Form 5472 / 1120 Non-Resident LLC Filings", display_order=3)
        ServiceFeature.objects.create(service=tax_svc, feature_text="Structured IRS Compliance & Defense Calls", display_order=4)
        print("[OK] Service: US Tax Return created.")

    # 3. Pricing Packages
    if not PricingPackage.objects.exists():
        PricingPackage.objects.create(
            package_name="Startup Web Pack",
            service=web_svc,
            price=1499.00,
            duration="One-Time",
            features="5 Dynamic Pages Layout\nBootstrap 5 Responsive Grid\nContact Form Database Setup\nAdmin Dashboard access\n1 Month Launch Maintenance",
            is_recommended=False,
            is_active=True
        )
        PricingPackage.objects.create(
            package_name="Corporate Brand Identity",
            service=design_svc,
            price=799.00,
            duration="One-Time",
            features="Vector Logo kit files\nColor palettes & fonts guide\n3 Custom UI mockups (Figma)\n5 Social media layouts\nPrint ready business card files",
            is_recommended=True,
            is_active=True
        )
        PricingPackage.objects.create(
            package_name="LLC Tax Prep Pack",
            service=tax_svc,
            price=399.00,
            duration="Annual",
            features="Form 1120 + 5472 Filing\nState Tax Filing included\nBookkeeping audits check\nIRS notice response assistance\n2 Consulting advice calls",
            is_recommended=False,
            is_active=True
        )
        print("[OK] Pricing Packages created.")

    # 4. Team Members
    if not TeamMember.objects.exists():
        TeamMember.objects.create(
            name="Sarah Jenkins",
            designation="Founder & CEO",
            photo="team/sarah.jpg",
            bio="Sarah has over 12 years of experience managing technology projects and business development, helping Zars IT deliver excellence.",
            skills="Leadership, Web Strategy, Agile Management",
            display_order=1,
            is_active=True
        )
        TeamMember.objects.create(
            name="Marcus Thorne",
            designation="Lead Web Architect",
            photo="team/marcus.jpg",
            bio="Marcus designs full-stack web architectures, specializing in Django, React, MySQL, and secure RESTful integrations.",
            skills="Django, React, MySQL, Python",
            display_order=2,
            is_active=True
        )
        TeamMember.objects.create(
            name="Elena Rostova",
            designation="Principal Graphic Designer",
            photo="team/elena.jpg",
            bio="Elena leads the branding division, designing visual identity guidelines, modern logos, and interactive Figma user interfaces.",
            skills="Figma, Photoshop, Illustrator, UI/UX",
            display_order=3,
            is_active=True
        )
        TeamMember.objects.create(
            name="Robert Chen",
            designation="Senior Tax Advisor",
            photo="team/robert.jpg",
            bio="Robert is a tax specialist helping companies and international LLC owners navigate IRS compliance and structure tax filings.",
            skills="IRS Filings, Tax Planning, Bookkeeping",
            display_order=4,
            is_active=True
        )
        print("[OK] Team Members created.")

    # 5. Testimonials
    if not Testimonial.objects.exists():
        Testimonial.objects.create(
            client_name="David King",
            client_company="Apex Retail Inc.",
            client_photo="testimonials/david.jpg",
            message="Zars IT built our custom web dashboard and database using Django and MySQL. The system is extremely fast and robust. The admin CMS allows us to edit homepage content in seconds.",
            rating=5,
            is_active=True
        )
        Testimonial.objects.create(
            client_name="Amanda Vance",
            client_company="NovaTech Solutions",
            client_photo="testimonials/amanda.jpg",
            message="The branding style guidelines and UI wireframes Elena designed for us completely revitalized our customer outreach. Exceptional attention to detail and professional communication.",
            rating=5,
            is_active=True
        )
        Testimonial.objects.create(
            client_name="Liam Murphy",
            client_company="Horizon LLC",
            client_photo="testimonials/liam.jpg",
            message="As a non-US resident LLC owner, IRS taxes were a major headache. Robert at Zars IT compiled and filed Form 5472 and Form 1120 flawlessly. Absolute peace of mind.",
            rating=5,
            is_active=True
        )
        print("[OK] Testimonials created.")

    # 6. FAQs
    if not FAQ.objects.exists():
        FAQ.objects.create(
            question="What technologies do you use for web development?",
            answer="We primarily build custom sites using Django (Python) for robust, secure, and fast backend systems, combined with MySQL for database storage, and React, Vue, or clean Bootstrap/Tailwind layouts for fully responsive frontends.",
            category="web_dev",
            display_order=1,
            is_active=True
        )
        FAQ.objects.create(
            question="How do we collaborate during branding or graphic design projects?",
            answer="We begin by capturing a discovery brief of your brand preferences. Then, our designers share responsive Figma links where you can view draft UI screens, logo directions, and comment directly before we deliver final files (SVG, SVG, and PNG format).",
            category="design",
            display_order=2,
            is_active=True
        )
        FAQ.objects.create(
            question="Do you help non-US residents file their business tax returns?",
            answer="Yes! We specialize in tax returns for non-resident LLC owners. We compile IRS Form 1120 and Form 5472 information, audit bookkeeping, and ensure complete federal compliance for your entity.",
            category="tax",
            display_order=3,
            is_active=True
        )
        FAQ.objects.create(
            question="Do you provide maintenance and security updates after launch?",
            answer="Absolutely. We offer tailored post-launch maintenance plans to monitor security patches, verify server uptime, conduct automated database backups, and add minor content upgrades.",
            category="general",
            display_order=4,
            is_active=True
        )
        print("[OK] FAQs created.")

    # 7. SEO Settings
    if not SEOSetting.objects.exists():
        pages = [
            ('home', 'Zars IT | Full Stack Web Dev, Graphic Design & US Tax Returns', 'Zars IT provides top-tier full stack web development, custom graphic design branding, and certified US tax return filings. Explore digital business solutions.', 'Web development, graphic design, US tax returns, tax filing LLC, Django developer, design firm'),
            ('about', 'About Us | Zars IT Story, Mission & Expert Team', 'Learn about Zars IT - our mission, vision, history, and the expert software developers, graphic artists, and certified tax accountants powering our systems.', 'about Zars IT, IT team, developers, tax advisors, design specialists'),
            ('services', 'Our Services | Custom Software, Branding & Tax Compliance', 'Zars IT provides tailored solutions: full-stack python Django sites, responsive Figma UI design, and federal tax form 1040/1120 filing.', 'IT services, developer services, branding design, IRS filing support'),
            ('portfolio', 'Our Portfolio | Case Studies & Projects Delivered', 'Explore Zars IT portfolio showcasing e-commerce databases, custom software portals, company logo kits, and business tax return solutions.', 'case studies, projects, portfolio, website launch, designs delivered'),
            ('blog', 'IT, Design & Tax Insights Blog | Zars IT', 'Stay informed with tutorials on python django coding, modern web frameworks, branding design guidelines, and business US tax return filings.', 'IT blog, tech articles, design tips, US tax help'),
            ('pricing', 'Pricing Packages | Web, Design & Tax Support Plans', 'Compare transparent, affordable pricing plans for start-up web development, brand style guides, and annual LLC tax filings.', 'pricing plans, development packages, logo costs, tax filing fee'),
            ('faq', 'FAQs | Zars IT Help Center & Common Questions', 'Find fast, helpful answers regarding our development cycles, Figma reviews, LLC tax filings, and post-launch support services.', 'FAQ, support, web questions, tax filing answers'),
            ('contact', 'Contact Us | Zars IT Support, Map & Call Lines', 'Get in touch with Zars IT consultants. Phone lines, office address, and contact forms for web development, design, and tax return inquiries.', 'contact us, email support, phone, address, map location'),
            ('quote', 'Request a Free Quote | Zars IT Proposal Wizard', 'Describe your software project, target deadlines, or tax entity structure to receive a custom proposal from Zars IT consultants.', 'get quote, project cost, project estimate, tax consultation request'),
        ]
        for name, title, desc, keys in pages:
            SEOSetting.objects.create(
                page_name=name,
                meta_title=title,
                meta_description=desc,
                meta_keywords=keys
            )
        print("[OK] SEO Settings created.")

    # 8. Blog Categories and Posts
    blog_categories = {
        "web-development": "Web Development",
        "graphic-design": "Graphic Design",
        "us-tax-returns": "US Tax Returns",
        "business-growth": "Business Growth",
    }
    category_map = {}
    for slug, name in blog_categories.items():
        category_map[slug], _ = BlogCategory.objects.get_or_create(
            slug=slug,
            defaults={"name": name, "is_active": True},
        )

    blog_posts = [
        {
            "title": "Tax Planning Strategies for Modern Startups",
            "slug": "tax-planning-strategies-startups",
            "category": "us-tax-returns",
            "author": "Robert Chen",
            "summary": "Discover deductions, entity decisions, and deadline habits that help young companies protect cash flow.",
            "tags": "Tax, Startups, Compliance",
            "seo_title": "Tax Planning Tips for Startups | Zars IT",
            "seo_description": "Learn how startups can choose business structures, maximize deductions, and leverage research credits.",
            "image": "blog/tax_planning_startups.png",
            "content": """
<p>Tax planning gives founders clearer cash flow, fewer deadline surprises, and cleaner records when they need financing or investor review.</p>
<h3>Start with the entity structure</h3>
<p>Your LLC, S corporation, partnership, or C corporation choice affects how profit is taxed and what filings are required each year.</p>
<h3>Track deductible startup costs</h3>
<p>Organizational expenses, software subscriptions, professional services, and launch costs should be separated from personal spending from day one.</p>
<h3>Review quarterly</h3>
<p>A short quarterly review helps catch missing documents, estimated tax gaps, and bookkeeping errors before they become expensive.</p>
""",
        },
        {
            "title": "How a Custom Django Dashboard Improves Business Operations",
            "slug": "custom-django-dashboard-business-operations",
            "category": "web-development",
            "author": "Marcus Thorne",
            "summary": "See how a tailored admin dashboard can replace spreadsheets, centralize workflows, and speed up daily decisions.",
            "tags": "Django, Dashboard, Web Development",
            "seo_title": "Custom Django Dashboard Benefits | Zars IT",
            "seo_description": "Explore how custom Django dashboards improve reporting, workflow control, and operations visibility.",
            "image": "blog/django_dashboard_operations.png",
            "content": """
<p>A custom dashboard turns disconnected tasks into one reliable operational workspace. Teams can view orders, leads, messages, documents, and reports without jumping between tools.</p>
<h3>Centralized data</h3>
<p>Django makes it practical to model business data clearly, secure role-based access, and expose only the screens each team needs.</p>
<h3>Faster reporting</h3>
<p>Instead of manually updating spreadsheets, managers can review live totals, filters, exports, and trend charts from the same system.</p>
""",
        },
        {
            "title": "Brand Identity Essentials for Service Businesses",
            "slug": "brand-identity-essentials-service-businesses",
            "category": "graphic-design",
            "author": "Elena Rostova",
            "summary": "A practical guide to logos, typography, color systems, and visual consistency for growing service brands.",
            "tags": "Branding, Graphic Design, Logo",
            "seo_title": "Brand Identity Essentials | Zars IT",
            "seo_description": "Learn the core brand identity assets every service business should prepare before scaling marketing.",
            "image": "blog/brand_identity_services.png",
            "content": """
<p>A strong service brand needs more than a logo. It needs a visual system that makes every proposal, web page, ad, and social post feel connected.</p>
<h3>Build reusable rules</h3>
<p>Typography, color, spacing, and icon styles should be documented so future materials stay consistent even when different people create them.</p>
<h3>Design for trust</h3>
<p>Clear layouts, readable type, and restrained visuals help prospects understand your offer quickly and feel confident contacting you.</p>
""",
        },
        {
            "title": "Responsive Website Features Clients Expect in 2026",
            "slug": "responsive-website-features-clients-expect-2026",
            "category": "web-development",
            "author": "Zars IT Team",
            "summary": "Mobile-first layouts, fast loading, accessible forms, SEO metadata, and CMS editing are now baseline expectations.",
            "tags": "Responsive Design, SEO, CMS",
            "seo_title": "Responsive Website Features for 2026 | Zars IT",
            "seo_description": "Review the website features modern clients expect from professional responsive business websites.",
            "image": "blog/responsive_website_features.png",
            "content": """
<p>Modern visitors judge a business website quickly. Pages need to load fast, adapt cleanly to every screen, and make contact actions obvious.</p>
<h3>Performance and accessibility</h3>
<p>Compressed media, readable contrast, keyboard-friendly navigation, and properly labeled forms all improve user experience and search quality.</p>
<h3>Editable content</h3>
<p>A CMS lets business teams update services, blogs, project galleries, and contact details without developer support for every small change.</p>
""",
        },
        {
            "title": "Graphic Design Files Every Business Should Keep Organized",
            "slug": "graphic-design-files-business-should-organize",
            "category": "graphic-design",
            "author": "Elena Rostova",
            "summary": "Understand which logo, print, web, and social media files to keep ready for campaigns and vendor requests.",
            "tags": "Graphic Design, Brand Assets, Print",
            "seo_title": "Graphic Design Files to Organize | Zars IT",
            "seo_description": "A checklist of brand and design file formats every business should keep organized for marketing use.",
            "image": "blog/design_files_organized.png",
            "content": """
<p>Keeping design files organized saves time whenever you launch an ad, order signage, redesign a website, or send assets to a partner.</p>
<h3>Keep source and export files</h3>
<p>Source files preserve editability, while SVG, PDF, PNG, and JPG exports make the brand usable across print and digital channels.</p>
<h3>Name assets clearly</h3>
<p>Folders for logos, colors, fonts, print templates, social graphics, and web images prevent last-minute confusion.</p>
""",
        },
        {
            "title": "US Tax Return Checklist for Non-Resident LLC Owners",
            "slug": "us-tax-return-checklist-non-resident-llc-owners",
            "category": "us-tax-returns",
            "author": "Robert Chen",
            "summary": "A plain-English checklist for documents, bookkeeping, forms, and deadlines non-resident LLC owners should prepare.",
            "tags": "Tax Returns, LLC, Non-Resident",
            "seo_title": "US Tax Checklist for Non-Resident LLC Owners | Zars IT",
            "seo_description": "Prepare documents and bookkeeping details for US LLC tax return filing as a non-resident owner.",
            "image": "blog/non_resident_llc_tax_checklist.png",
            "content": """
<p>Non-resident LLC owners often need clean bookkeeping, ownership records, transaction summaries, and the correct federal forms to stay compliant.</p>
<h3>Prepare the basics</h3>
<p>Collect EIN letters, formation documents, bank statements, invoices, expense receipts, and payment processor reports before filing season.</p>
<h3>Check reportable transactions</h3>
<p>Related-party transactions and foreign ownership details can affect filing requirements, so they should be reviewed carefully.</p>
""",
        },
    ]
    for post in blog_posts:
        BlogPost.objects.update_or_create(
            slug=post["slug"],
            defaults={
                "title": post["title"],
                "featured_image": post["image"],
                "category": category_map[post["category"]],
                "author_name": post["author"],
                "short_summary": post["summary"],
                "full_content": post["content"],
                "tags": post["tags"],
                "is_active": True,
                "seo_title": post["seo_title"],
                "seo_description": post["seo_description"],
            },
        )
    print("[OK] Blog categories and posts synced.")

    # 9. Portfolio Projects
    portfolio_projects = [
        {
            "title": "Apex Custom E-Commerce System",
            "slug": "apex-ecommerce-system",
            "category": "web_dev",
            "client": "Apex Retail Inc.",
            "summary": "A high-performance online storefront with inventory databases, admin dashboards, and secure checkout.",
            "description": """
<p>Apex Retail needed a custom shopping engine that could handle large product catalogs and synchronize online orders with warehouse inventory.</p>
<h4>Our Solution</h4>
<p>Zars IT built a Django and MySQL platform with optimized product search, stock alerts, Stripe checkout, and responsive storefront pages.</p>
<h4>Results</h4>
<p>The client gained faster checkout, easier catalog management, and a stable foundation for future retail campaigns.</p>
""",
            "tech": "Python, Django, MySQL, Bootstrap 5, Stripe API",
            "url": "https://apexretail.example.com",
            "date": datetime.date(2026, 4, 15),
            "image": "portfolio/apex_ecommerce_system.png",
        },
        {
            "title": "BluePeak Client Booking Portal",
            "slug": "bluepeak-client-booking-portal",
            "category": "web_dev",
            "client": "BluePeak Consulting",
            "summary": "A responsive appointment and client intake portal with automated emails and internal scheduling tools.",
            "description": """
<p>BluePeak wanted to reduce back-and-forth emails for consultations and capture project details before discovery calls.</p>
<h4>Our Solution</h4>
<p>We delivered a secure booking workflow, intake forms, staff notifications, and an admin panel for managing appointments.</p>
""",
            "tech": "Django, PostgreSQL, Bootstrap 5, Email Automation",
            "url": "https://bluepeak.example.com",
            "date": datetime.date(2026, 3, 22),
            "image": "portfolio/bluepeak_booking_portal.png",
        },
        {
            "title": "NovaTech Brand Identity System",
            "slug": "novatech-brand-identity-system",
            "category": "design",
            "client": "NovaTech Solutions",
            "summary": "A complete identity package with logo marks, color rules, typography, pitch deck visuals, and social templates.",
            "description": """
<p>NovaTech needed a sharper visual system before launching a new B2B product line.</p>
<h4>Our Solution</h4>
<p>We created logo variations, typography rules, color palettes, brand usage guidelines, presentation templates, and campaign-ready social graphics.</p>
""",
            "tech": "Figma, Adobe Illustrator, Adobe Photoshop, Brand Guidelines",
            "url": "",
            "date": datetime.date(2026, 2, 18),
            "image": "portfolio/novatech_brand_identity.png",
        },
        {
            "title": "BrightLeaf Social Media Design Kit",
            "slug": "brightleaf-social-media-design-kit",
            "category": "design",
            "client": "BrightLeaf Wellness",
            "summary": "A reusable set of social media, flyer, and ad templates designed for consistent monthly campaigns.",
            "description": """
<p>BrightLeaf needed polished campaign visuals without redesigning every post from scratch.</p>
<h4>Our Solution</h4>
<p>Zars IT designed a modular template kit for promotional posts, educational slides, event flyers, and paid ad variations.</p>
""",
            "tech": "Canva, Figma, Photoshop, Social Media Templates",
            "url": "",
            "date": datetime.date(2026, 1, 30),
            "image": "portfolio/brightleaf_social_design_kit.png",
        },
        {
            "title": "Horizon LLC Non-Resident Tax Filing",
            "slug": "horizon-llc-non-resident-tax-filing",
            "category": "tax",
            "client": "Horizon LLC",
            "summary": "Annual federal filing support for a non-resident-owned LLC, including bookkeeping review and form preparation.",
            "description": """
<p>Horizon LLC needed guidance on US federal compliance as a foreign-owned single-member LLC.</p>
<h4>Our Solution</h4>
<p>We reviewed transactions, organized bookkeeping records, prepared required federal forms, and documented filing steps for future years.</p>
""",
            "tech": "IRS Compliance, Form 1120, Form 5472, Bookkeeping Review",
            "url": "",
            "date": datetime.date(2026, 4, 5),
            "image": "portfolio/horizon_llc_tax_filing.png",
        },
        {
            "title": "CedarWorks Contractor Tax Package",
            "slug": "cedarworks-contractor-tax-package",
            "category": "tax",
            "client": "CedarWorks Studio",
            "summary": "Tax return preparation and expense categorization for an independent contractor with mixed digital income streams.",
            "description": """
<p>CedarWorks needed a clearer tax package covering freelance service income, platform payments, and business expenses.</p>
<h4>Our Solution</h4>
<p>We categorized deductible expenses, reconciled processor reports, prepared filing summaries, and explained estimated tax planning for the next cycle.</p>
""",
            "tech": "Tax Preparation, Expense Review, 1099 Reporting, Estimated Taxes",
            "url": "",
            "date": datetime.date(2026, 3, 8),
            "image": "portfolio/cedarworks_tax_package.png",
        },
    ]
    for project in portfolio_projects:
        Project.objects.update_or_create(
            slug=project["slug"],
            defaults={
                "title": project["title"],
                "category": project["category"],
                "client_name": project["client"],
                "main_image": project["image"],
                "short_description": project["summary"],
                "full_description": project["description"],
                "technologies_used": project["tech"],
                "project_url": project["url"],
                "completion_date": project["date"],
                "is_active": True,
            },
        )
    print("[OK] Portfolio projects synced.")

    # 10. Media Gallery Starter Images
    if not MediaImage.objects.exists():
        gallery_images = [
            ("Homepage Hero Workspace", "site/hero_bg.png", "hero", "Modern IT company workspace with team collaboration", "Homepage hero background"),
            ("About Company Workspace", "site/about_workspace.png", "about", "Professional office workspace for Zars IT", "About section image"),
            ("Web Development Service", "services/web_development.png", "service_banner", "Developer dashboard and code workspace", "Web development banner"),
            ("Graphic Design Service", "services/graphic_design.png", "service_card", "Creative branding and design workspace", "Graphic design card image"),
            ("US Tax Return Service", "services/us_tax_returns.png", "service_card", "Tax documents and calculator on a desk", "US tax return card image"),
            ("Blog Featured Image", "blog/blog_default.png", "blog", "Business tax planning and startup paperwork", "Default blog image"),
            ("Portfolio Project Image", "portfolio/project_default.png", "portfolio", "Modern e-commerce dashboard project", "Default portfolio image"),
            ("CTA Technology Background", "site/hero_bg.png", "cta", "Digital technology background for call to action sections", "CTA background"),
            ("Contact Page Banner", "site/about_workspace.png", "contact", "Professional support team workspace", "Contact page banner"),
        ]
        for order, (title, image_file, category, alt_text, caption) in enumerate(gallery_images, start=1):
            MediaImage.objects.create(
                title=title,
                image_file=image_file,
                category=category,
                alt_text=alt_text,
                caption=caption,
                display_order=order,
                is_active=True,
            )
        print("[OK] Media gallery starter images created.")

    print("Data seeding completed successfully!")

if __name__ == '__main__':
    load_data()
