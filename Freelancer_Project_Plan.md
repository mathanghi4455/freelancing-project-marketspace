# 🚀 FREELANCER — Full Project Plan
**Platform:** Connect Freelancers with Organizations  
**Tech Stack:** Python (Backend) + HTML/CSS/JS (Frontend)  
**Version:** 1.0  

---

## 📌 PROJECT OVERVIEW

**Freelancer** is a web platform that bridges the gap between skilled freelancers and companies seeking short-term professional services. Freelancers can build profiles, discover projects, submit proposals, and get paid — all in one place. Organizations can post projects, review proposals, hire talent, and leave reviews.

---

## 🎯 CORE GOALS

- Allow freelancers to create rich, skill-based profiles
- Allow companies to post short-term project opportunities
- Enable proposal submission and negotiation
- Handle payment tracking and milestone releases
- Support a rating and review ecosystem

---

## 🏗️ TECH STACK

| Layer | Technology |
|---|---|
| Backend Framework | Python — Flask or Django |
| Database | PostgreSQL (via SQLAlchemy ORM) |
| Authentication | Flask-Login / JWT Tokens |
| Frontend | HTML5 + CSS3 + Vanilla JS (or Bootstrap 5) |
| Templating Engine | Jinja2 (Flask) or Django Templates |
| File Uploads | Flask-Uploads / Django FileField |
| Payment Tracking | Manual milestone system (Stripe-ready) |
| Email Notifications | Flask-Mail / Django Email |
| Deployment | Render / Railway / PythonAnywhere |

---

## 👥 USER ROLES

### 1. Freelancer
- Registers with skills, bio, portfolio, hourly rate
- Browses and applies to projects
- Submits proposals with cover letter + price
- Tracks payment milestones
- Receives reviews after project completion

### 2. Client (Organization / Company)
- Registers as a company
- Posts projects with budget, deadline, required skills
- Reviews incoming proposals
- Hires freelancers and tracks milestones
- Leaves reviews for completed work

### 3. Admin
- Manages users, projects, disputes
- Views platform analytics
- Can suspend or verify accounts

---

## 📄 PAGES — COMPLETE LIST

### 🔓 Public Pages (No Login Required)
| Page | URL | Description |
|---|---|---|
| Home / Landing | `/` | Hero section, how it works, stats, CTA |
| Browse Projects | `/projects` | List of all open projects with filters |
| Project Detail | `/projects/<id>` | Full project info, budget, deadline, skills |
| Freelancer Directory | `/freelancers` | Browse freelancer profiles |
| Freelancer Profile | `/freelancers/<id>` | Public portfolio, skills, reviews |
| Register | `/register` | Choose role: Freelancer or Client |
| Login | `/login` | Email + password login |
| About | `/about` | Platform mission and team |
| Contact | `/contact` | Contact form |

---

### 🔐 Freelancer Dashboard Pages
| Page | URL | Description |
|---|---|---|
| Dashboard | `/dashboard/freelancer` | Overview — active bids, earnings, notifications |
| Edit Profile | `/dashboard/freelancer/profile` | Update skills, bio, portfolio, rates |
| Browse Projects | `/dashboard/freelancer/projects` | Filtered project discovery |
| My Proposals | `/dashboard/freelancer/proposals` | All submitted proposals + status |
| Submit Proposal | `/projects/<id>/apply` | Proposal form with cover letter + bid |
| Active Projects | `/dashboard/freelancer/active` | Ongoing hired projects |
| Earnings | `/dashboard/freelancer/earnings` | Payment history + milestones |
| Reviews Received | `/dashboard/freelancer/reviews` | Client ratings and feedback |
| Messages | `/dashboard/messages` | In-platform messaging with clients |
| Notifications | `/dashboard/notifications` | System alerts and updates |

---

### 🔐 Client Dashboard Pages
| Page | URL | Description |
|---|---|---|
| Dashboard | `/dashboard/client` | Overview — posted projects, hired freelancers |
| Post a Project | `/dashboard/client/post-project` | New project form |
| My Projects | `/dashboard/client/projects` | All posted projects + status |
| Project Proposals | `/projects/<id>/proposals` | View all bids for a project |
| Hired Freelancers | `/dashboard/client/hired` | Active contracts |
| Milestone Tracker | `/dashboard/client/milestones/<project_id>` | Release/track payments per milestone |
| Reviews Given | `/dashboard/client/reviews` | Reviews left for freelancers |
| Messages | `/dashboard/messages` | In-platform messaging |
| Company Profile | `/dashboard/client/profile` | Edit company info |

---

### 🔐 Admin Pages
| Page | URL | Description |
|---|---|---|
| Admin Dashboard | `/admin` | Platform stats overview |
| Users Management | `/admin/users` | List, ban, verify users |
| Projects Management | `/admin/projects` | Review and moderate projects |
| Disputes | `/admin/disputes` | Handle flagged contracts |
| Reviews Management | `/admin/reviews` | Moderate inappropriate reviews |

---

## 🗃️ DATABASE MODELS

### User
```
id, email, password_hash, role (freelancer/client/admin),
name, avatar, bio, location, joined_date, is_verified, is_active
```

### FreelancerProfile
```
id, user_id (FK), headline, skills (JSON array), hourly_rate,
portfolio_links (JSON), experience_years, availability (full/part-time)
```

### ClientProfile
```
id, user_id (FK), company_name, company_website,
industry, company_size, description
```

### Project
```
id, client_id (FK), title, description, required_skills (JSON),
budget_min, budget_max, deadline, status (open/in-progress/closed/completed),
created_at
```

### Proposal
```
id, project_id (FK), freelancer_id (FK), cover_letter,
bid_amount, estimated_days, status (pending/accepted/rejected),
submitted_at
```

### Contract
```
id, project_id (FK), freelancer_id (FK), client_id (FK),
agreed_amount, start_date, end_date, status (active/completed/disputed)
```

### Milestone
```
id, contract_id (FK), title, description, amount,
due_date, status (pending/submitted/approved/paid)
```

### Review
```
id, reviewer_id (FK), reviewee_id (FK), contract_id (FK),
rating (1-5), comment, created_at
```

### Message
```
id, sender_id (FK), receiver_id (FK), body, sent_at, is_read
```

### Notification
```
id, user_id (FK), message, type, is_read, created_at
```

---

## ⚙️ FUNCTIONAL REQUIREMENTS

### Authentication & Security
- [ ] User registration with role selection
- [ ] Email verification on signup
- [ ] Secure login with hashed passwords (bcrypt)
- [ ] Session management or JWT tokens
- [ ] Password reset via email
- [ ] Role-based access control (RBAC)

### Freelancer Features
- [ ] Create and edit profile with skills, bio, portfolio links
- [ ] Upload profile picture
- [ ] Browse and search/filter projects by skill, budget, deadline
- [ ] Submit proposals with cover letter and bid
- [ ] Withdraw a proposal before it's accepted
- [ ] View proposal status (pending / accepted / rejected)
- [ ] Track active projects and milestones
- [ ] View payment history
- [ ] Leave review for clients after project

### Client Features
- [ ] Post new projects with full details
- [ ] Edit or close posted projects
- [ ] Browse freelancers and view public profiles
- [ ] View all proposals for a project
- [ ] Accept one proposal (auto-rejects others)
- [ ] Create milestones for a contract
- [ ] Mark milestones as paid
- [ ] Leave review for freelancers

### Proposal System
- [ ] Each freelancer can submit one proposal per project
- [ ] Cover letter + bid amount + estimated timeline
- [ ] Proposal status tracking
- [ ] Client can shortlist, accept, or reject proposals

### Payment & Milestones
- [ ] Client defines milestones (e.g., 30% upfront, 70% on delivery)
- [ ] Freelancer submits work; client marks milestone complete
- [ ] Payment history visible on both sides
- [ ] Future: Stripe integration for real payment flow

### Reviews & Ratings
- [ ] After contract completion, both sides can leave a review
- [ ] Star rating (1–5) + written comment
- [ ] Average rating shown on profiles
- [ ] Reviews cannot be edited after 24 hours

### Messaging
- [ ] In-platform direct messaging between freelancer and client
- [ ] Message notification badge
- [ ] Message history stored per conversation thread

---

## 🗂️ PROJECT FOLDER STRUCTURE

```
freelancer/
│
├── app/
│   ├── __init__.py              # App factory
│   ├── config.py                # Config (dev/prod)
│   ├── extensions.py            # db, login_manager, mail
│   │
│   ├── models/
│   │   ├── user.py
│   │   ├── project.py
│   │   ├── proposal.py
│   │   ├── contract.py
│   │   ├── milestone.py
│   │   ├── review.py
│   │   └── message.py
│   │
│   ├── routes/
│   │   ├── auth.py              # /login, /register, /logout
│   │   ├── public.py            # /, /about, /contact, /projects (public)
│   │   ├── freelancer.py        # /dashboard/freelancer/*
│   │   ├── client.py            # /dashboard/client/*
│   │   ├── proposals.py         # /projects/<id>/apply
│   │   ├── messages.py          # /dashboard/messages
│   │   └── admin.py             # /admin/*
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── auth/
│   │   │   ├── login.html
│   │   │   └── register.html
│   │   ├── public/
│   │   │   ├── projects.html
│   │   │   ├── project_detail.html
│   │   │   ├── freelancers.html
│   │   │   └── freelancer_profile.html
│   │   ├── freelancer/
│   │   │   ├── dashboard.html
│   │   │   ├── profile_edit.html
│   │   │   ├── proposals.html
│   │   │   ├── active_projects.html
│   │   │   └── earnings.html
│   │   ├── client/
│   │   │   ├── dashboard.html
│   │   │   ├── post_project.html
│   │   │   ├── my_projects.html
│   │   │   ├── proposals_list.html
│   │   │   └── milestones.html
│   │   ├── messages/
│   │   │   └── inbox.html
│   │   └── admin/
│   │       └── dashboard.html
│   │
│   └── static/
│       ├── css/
│       │   ├── style.css
│       │   └── dashboard.css
│       ├── js/
│       │   ├── main.js
│       │   └── proposals.js
│       └── uploads/
│           └── avatars/
│
├── migrations/                  # Flask-Migrate DB migrations
├── tests/
│   ├── test_auth.py
│   ├── test_projects.py
│   └── test_proposals.py
│
├── requirements.txt
├── .env
├── .gitignore
├── run.py                       # Entry point
└── README.md
```

---

## 🛣️ DEVELOPMENT ROADMAP

### ✅ PHASE 1 — Foundation (Week 1–2)
- [ ] Project setup: Flask app factory, config, extensions
- [ ] Database schema design and SQLAlchemy models
- [ ] User registration and login (with hashed passwords)
- [ ] Role selection at registration (freelancer / client)
- [ ] Base HTML template with navbar and footer
- [ ] Home / Landing page (static)

### ✅ PHASE 2 — Profiles & Projects (Week 3–4)
- [ ] Freelancer profile creation and edit page
- [ ] Public freelancer directory and individual profile page
- [ ] Client: post a project form
- [ ] Public project listing page with search and filters
- [ ] Project detail page

### ✅ PHASE 3 — Proposal System (Week 5)
- [ ] Freelancer proposal submission form
- [ ] Client: view proposals for their project
- [ ] Accept / reject proposal logic
- [ ] Proposal status tracking on freelancer side

### ✅ PHASE 4 — Contracts & Milestones (Week 6)
- [ ] Auto-create contract on proposal acceptance
- [ ] Milestone creation (client sets up payment stages)
- [ ] Freelancer marks work submitted per milestone
- [ ] Client marks milestone as paid

### ✅ PHASE 5 — Reviews & Messaging (Week 7)
- [ ] Review form for both parties post-contract
- [ ] Average rating display on profiles
- [ ] In-platform messaging between matched users
- [ ] Notification system (on proposal, hire, payment)

### ✅ PHASE 6 — Admin & Polish (Week 8)
- [ ] Admin panel — user and project management
- [ ] Email notifications (signup, proposal updates, payment)
- [ ] Error pages (404, 403, 500)
- [ ] Responsive design (mobile-friendly)
- [ ] Input validation and flash messages
- [ ] Final testing + deployment

---

## 🔒 SECURITY CHECKLIST

- [ ] All passwords hashed with bcrypt
- [ ] CSRF protection on all forms (Flask-WTF)
- [ ] Input sanitization (no raw SQL, use ORM)
- [ ] File upload type validation (avatars only images)
- [ ] Role-based route protection with decorators
- [ ] Sensitive routes require login (`@login_required`)
- [ ] Users can only edit their own data
- [ ] Environment variables in `.env` (never hardcoded)

---

## 📦 PYTHON DEPENDENCIES (requirements.txt)

```
Flask==3.0.0
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Flask-WTF==1.2.1
Flask-Migrate==4.0.5
Flask-Mail==0.10.0
Flask-Uploads==0.2.1
psycopg2-binary==2.9.9
bcrypt==4.1.2
python-dotenv==1.0.0
WTForms==3.1.1
Pillow==10.2.0
```

---

## 🎨 UI / DESIGN GUIDELINES

- **Primary Color:** #2563EB (Blue)
- **Accent Color:** #10B981 (Green — for success/payment)
- **Warning Color:** #F59E0B (Amber — for pending)
- **Font:** Inter or Poppins (Google Fonts)
- **Framework:** Bootstrap 5 (CDN)
- **Icons:** Font Awesome 6 (CDN)
- **Style:** Clean, minimal, professional — card-based layouts

---

## 🧪 TESTING PLAN

| Test Type | Tools | What to Test |
|---|---|---|
| Unit Tests | pytest | Models, utility functions |
| Route Tests | Flask test client | Auth flows, form submissions |
| Integration | pytest + SQLite | End-to-end workflows |
| Manual | Browser | All pages, edge cases |

---

## 🚀 DEPLOYMENT PLAN

1. Push code to **GitHub**
2. Create a **PostgreSQL** database (ElephantSQL / Supabase free tier)
3. Deploy on **Render.com** or **Railway.app** (free tier supports Python)
4. Set environment variables on platform dashboard
5. Run `flask db upgrade` to apply migrations
6. Configure custom domain (optional)

---

## 📋 FUTURE ENHANCEMENTS (v2.0)

- [ ] Stripe integration for real payments and escrow
- [ ] Real-time messaging with WebSockets (Flask-SocketIO)
- [ ] Video intro uploads for freelancers
- [ ] AI-powered project-to-freelancer matching
- [ ] Subscription plans (Pro Freelancer, Featured Projects)
- [ ] Mobile app (React Native)
- [ ] Contract PDF generation
- [ ] Multi-language support

---

*Document Version: 1.0 | Project: Freelancer Platform | Stack: Python + HTML*
