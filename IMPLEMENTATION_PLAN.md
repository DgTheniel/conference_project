# ConferenceHub - Student Conference Discovery Platform
## Implementation Plan

**Version:** 2.0  
**Last Updated:** January 30, 2026  
**Status:** Planning Phase

---

## 1. Executive Summary

A **single-portal online platform** designed to help **students worldwide** discover and connect with conferences, exhibitions, fellowships, grants, and workshops. The platform emphasizes:

- **Fully funded / Sponsored opportunities** for students with limited resources
- **Community-driven discovery** to reach more students globally
- **Ride-hailing-like UX** - fast, intuitive, one-tap conference discovery
- **Student networking** and peer recommendations

### Target Audience
- **Primary:** University students (undergrad, graduate, PhD)
- **Secondary:** High school students, recent graduates, young researchers
- **Geographic Focus:** Global (with localization support)

### Core Value Proposition
> "Find your next conference in 30 seconds - just like hailing a ride"

---

## 2. Technical Architecture

### 2.1 Technology Stack (Finalized)

| Layer | Technology | Rationale |
|-------|------------|-----------|
| **Backend Framework** | Frappe | Leverages existing bench setup, rapid API development |
| **Database** | MariaDB | Native Frappe support, reliable for structured data |
| **Search Engine** | Meilisearch | Typo-tolerant, fast full-text search, easy setup |
| **Task Queue** | Redis + Frappe Background Jobs | Scheduled data ingestion |
| **AI/ML Services** | OpenAI API / Local LLM | Event categorization & extraction |
| **Web Frontend** | **React + Vite + Tailwind CSS** | Zapier-like CLI app structure, modern SPA |
| **Mobile App** | **React Native + NativeWind** | Tailwind for React Native, single codebase iOS/Android |
| **UI Framework** | **NativeWind (Tailwind CSS)** | Consistent styling across web & mobile |    
| **Notifications** | Firebase Cloud Messaging + Email | Push & email alerts |
| **Caching** | Redis | Performance optimization |
| **CLI Structure** | **Commander.js / Oclif** | Zapier-like command structure for dev tooling |

### 2.2 Web Frontend Architecture (Zapier-like CLI Structure)

```
conference-web/
├── src/
│   ├── app/                    # App shell & routing
│   │   ├── App.tsx
│   │   ├── Router.tsx
│   │   └── providers/
│   ├── commands/               # CLI-like command pattern
│   │   ├── search/             # /search command
│   │   │   ├── SearchCommand.tsx
│   │   │   ├── filters.ts
│   │   │   └── handlers.ts
│   │   ├── discover/           # /discover command  
│   │   ├── apply/              # /apply command
│   │   ├── save/               # /save command
│   │   └── share/              # /share command
│   ├── components/             # Shared UI components
│   │   ├── ui/                 # Base components (Button, Card, Input)
│   │   ├── conference/         # Conference-specific components
│   │   ├── community/          # Community components
│   │   └── layout/             # Layout components
│   ├── hooks/                  # Custom React hooks
│   │   ├── useConferences.ts
│   │   ├── useCommunity.ts
│   │   └── useSearch.ts
│   ├── services/               # API services
│   │   ├── api.ts
│   │   ├── conferences.ts
│   │   └── community.ts
│   ├── stores/                 # State management (Zustand)
│   │   ├── conferenceStore.ts
│   │   ├── userStore.ts
│   │   └── communityStore.ts
│   └── styles/                 # Tailwind config
│       └── tailwind.config.js
├── cli/                        # Dev CLI tooling (Zapier-inspired)
│   ├── commands/
│   │   ├── scaffold.ts         # Generate components
│   │   ├── api.ts              # API testing
│   │   └── seed.ts             # Seed data
│   └── index.ts
└── package.json

# Usage example (CLI-like interaction in UI):
# User types: "conferences in germany for CS students funded"
# System parses: { location: "germany", field: "CS", funding: "funded" }
```

### 2.3 Mobile App Architecture (NativeWind)

```
conference-mobile/
├── src/
│   ├── app/                    # Expo Router app directory
│   │   ├── (tabs)/             # Tab navigation
│   │   │   ├── index.tsx       # Discover (Home)
│   │   │   ├── search.tsx      # Search
│   │   │   ├── saved.tsx       # Saved conferences
│   │   │   ├── community.tsx   # Community feed
│   │   │   └── profile.tsx     # Profile
│   │   ├── conference/
│   │   │   └── [id].tsx        # Conference detail
│   │   ├── _layout.tsx
│   │   └── +not-found.tsx
│   ├── components/
│   │   ├── ui/                 # NativeWind styled components
│   │   │   ├── Button.tsx
│   │   │   ├── Card.tsx
│   │   │   ├── Input.tsx
│   │   │   └── Badge.tsx
│   │   ├── ConferenceCard.tsx  # Ride-hailing style card
│   │   ├── QuickFilter.tsx     # Swipeable filters
│   │   ├── MapView.tsx         # Conference locations
│   │   └── CommunityPost.tsx
│   ├── hooks/
│   ├── services/
│   ├── stores/
│   └── utils/
├── tailwind.config.js          # NativeWind config
├── nativewind-env.d.ts
└── package.json
```

### 2.4 System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                           STUDENT PORTAL (Single Entry Point)               │
├──────────────────────────────┬──────────────────────────────────────────────┤
│   Web App (React + Vite)     │   Mobile App (React Native + NativeWind)     │
│   Zapier-like CLI UX         │   Ride-hailing style discovery               │
│   Tailwind CSS               │   Tailwind via NativeWind                    │
└─────────────┬────────────────┴─────────────┬────────────────────────────────┘
              │                              │
              └──────────────┬───────────────┘
                             │ REST API / WebSocket
              ┌──────────────┴───────────────┐
              │        FRAPPE API GATEWAY    │
              │   (Rate Limiting, Auth, JWT) │
              └──────────────┬───────────────┘
                             │
┌────────────────────────────┴────────────────────────────────────────────────┐
│                          APPLICATION LAYER (Frappe)                         │
├────────────┬────────────┬────────────┬────────────┬────────────┬───────────┤
│ Conference │  Student   │  Search    │ Community  │  Notif     │    AI     │
│  Service   │  Service   │  Service   │  Service   │  Service   │  Service  │
└────────────┴────────────┴────────────┴────────────┴────────────┴───────────┘
                             │
┌────────────────────────────┴────────────────────────────────────────────────┐
│                             DATA LAYER                                       │
├────────────┬────────────┬────────────┬──────────────────────────────────────┤
│  MariaDB   │   Redis    │ Meilisearch│       File Storage (S3/Local)        │
└────────────┴────────────┴────────────┴──────────────────────────────────────┘
                             │
┌────────────────────────────┴────────────────────────────────────────────────┐
│                          DATA INGESTION LAYER                                │
├────────────┬────────────┬───────────────────────────────────────────────────┤
│  Scrapers  │ API Clients│    AI Processors (Categorization/Extraction)      │
└────────────┴────────────┴───────────────────────────────────────────────────┘
```

---

## 3. Student-Centric Features

### 3.1 Core Features (MVP)

| Feature | Description | Priority |
|---------|-------------|----------|
| **Quick Search** | Ride-hailing-style search - "CS conference germany funded" | P0 |
| **Smart Filters** | Swipeable chips: Funded/Field/Location/Deadline | P0 |
| **Conference Feed** | Personalized feed based on preferences | P0 |
| **One-Tap Save** | Save conferences for later | P0 |
| **Deadline Alerts** | Push notifications for approaching deadlines | P0 |
| **Student Verification** | Verify with .edu email for exclusive content | P1 |

### 3.2 Community Features (How to Reach More Students)

| Feature | Description | Priority |
|---------|-------------|----------|
| **Student Referrals** | "Invite friends, unlock premium features" | P0 |
| **Experience Sharing** | Students share their conference experiences | P1 |
| **University Ambassadors** | Student reps at each university | P1 |
| **Study Group Matching** | Connect with students attending same conference | P2 |
| **Conference Reviews** | Rate and review conferences attended | P1 |
| **WhatsApp/Discord Integration** | Share directly to student groups | P0 |
| **Campus Leaderboards** | Which university has most active users | P2 |
| **Peer Recommendations** | "Students like you also attended..." | P2 |

### 3.3 Virality Mechanisms

```
┌─────────────────────────────────────────────────────────────────┐
│                    STUDENT GROWTH FLYWHEEL                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│    ┌─────────┐      ┌──────────┐      ┌─────────────┐          │
│    │ Student │ ───▶ │ Discovers│ ───▶ │ Shares with │          │
│    │ Signs Up│      │Conference│      │ Friends     │          │
│    └─────────┘      └──────────┘      └──────┬──────┘          │
│         ▲                                     │                 │
│         │                                     ▼                 │
│    ┌────┴─────┐                        ┌──────────────┐        │
│    │ Unlocks  │ ◀─────────────────── │ Friends     │          │
│    │ Rewards  │                        │ Join         │         │
│    └──────────┘                        └──────────────┘        │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

VIRAL CHANNELS:
1. WhatsApp Status: "I found 5 funded conferences in my field!"
2. Instagram Stories: Conference countdown cards
3. University Email Lists: Weekly digest opt-in
4. Discord/Slack Bots: /conference search command
5. LinkedIn: Professional conference discovery
```

---

## 4. Database Schema (Student-Centric)

### 4.1 Core DocTypes

```
Conference (renamed from Event for clarity)
├── title (Data)
├── slug (Data, unique)
├── organizer (Data)
├── description (Text Editor)
├── field_of_study (Link → FieldOfStudy)
├── conference_type (Select: Conference/Workshop/Fellowship/Grant/Hackathon/Summer School)
├── sponsorship_type (Select: Fully Sponsored/Partially Sponsored/Registration Waiver/Not Sponsored)
├── sponsorship_details (Text) - What's covered
├── eligibility_summary (Small Text)
├── academic_level (Multi Select: Undergrad/Masters/PhD/Postdoc/Any)
├── location_type (Select: In-Person/Online/Hybrid)
├── country (Link → Country)
├── city (Data)
├── venue (Data)
├── application_deadline (Datetime)
├── conference_start_date (Date)
├── conference_end_date (Date)
├── application_url (Data, URL)
├── official_website (Data, URL)
├── source_url (Data)
├── status (Select: Active/Archived/Draft)
├── is_verified (Check)
├── is_featured (Check)
├── view_count (Int)
├── save_count (Int)
├── share_count (Int)

StudentProfile
├── user (Link → User)
├── university (Data)
├── university_email (Data) - for verification
├── is_verified_student (Check)
├── academic_level (Select: Undergrad/Masters/PhD/Postdoc)
├── field_of_study (Link → FieldOfStudy)
├── country (Link → Country)
├── graduation_year (Int)
├── bio (Small Text)
├── linkedin_url (Data)
├── referral_code (Data, unique)
├── referred_by (Link → StudentProfile)
├── points (Int) - gamification
├── badges (Table MultiSelect → Badge)

FieldOfStudy
├── name (Data)
├── slug (Data)
├── icon (Data)
├── parent_field (Link → FieldOfStudy)

CommunityPost
├── author (Link → StudentProfile)
├── post_type (Select: Experience/Question/Tip/Announcement)
├── title (Data)
├── content (Text Editor)
├── related_conference (Link → Conference)
├── images (Attach Multiple)
├── likes_count (Int)
├── comments_count (Int)
├── is_featured (Check)

ConferenceReview
├── student (Link → StudentProfile)
├── conference (Link → Conference)
├── rating (Int, 1-5)
├── title (Data)
├── content (Text)
├── attended_year (Int)
├── would_recommend (Check)
├── helpful_count (Int)

Referral
├── referrer (Link → StudentProfile)
├── referred_email (Data)
├── referred_user (Link → StudentProfile)
├── status (Select: Pending/Completed/Expired)
├── points_awarded (Int)
├── created_at (Datetime)

Badge
├── name (Data)
├── icon (Data)
├── description (Text)
├── criteria (JSON) - how to earn
├── points_value (Int)

CuratedLink (NEW - for LinkedIn/X/Instagram/Blog content)
├── title (Data)
├── description (Small Text) - brief preview
├── external_url (Data, URL) - original LinkedIn/X/website link
├── source_platform (Select: LinkedIn/X-Twitter/Instagram/Blog/YouTube/Official-Website/Other)
├── thumbnail_url (Data) - preview image
├── related_conference (Link → Conference) - optional link to full listing
├── field_of_study (Link → FieldOfStudy)
├── content_type (Select: Announcement/Call-for-Papers/Deadline-Reminder/Experience/News)
├── tags (Table MultiSelect → Tag)
├── submitted_by (Link → StudentProfile) - community submissions
├── is_verified (Check)
├── is_featured (Check)
├── click_count (Int)
├── save_count (Int)
├── posted_date (Date) - when originally posted on source
├── created_at (Datetime)
├── expires_at (Date) - auto-archive after deadline

DataSource (for scraper management)
├── name (Data)
├── url (Data, URL)
├── source_type (Select: Scraper/API/RSS/Manual)
├── scrape_config (JSON) - CSS selectors, etc.
├── api_key (Password) - if needed
├── is_active (Check)
├── fetch_frequency_hours (Int)
├── last_fetched (Datetime)
├── last_status (Select: Success/Failed/Partial)
├── total_items_fetched (Int)
├── last_error (Text)
```

---

## 5. Data Collection Strategy (FREE & Legal)

### 5.1 Content Types on Platform

| Type | Source | Storage | User Action |
|------|--------|---------|-------------|
| **Full Listings** | WikiCFP, Conference Alerts | Complete data in DB | View details on platform |
| **Curated Links** | LinkedIn, X, Instagram, Blogs | Link + preview only | Redirect to original site |
| **Community Posts** | User submissions | Full content | View on platform |

### 5.2 Data Sources (Tiered Approach)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         DATA COLLECTION PYRAMID                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  TIER 1: FREE SCRAPING (Primary - 70% of data)                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ • WikiCFP.com - CS/Tech conferences (5000+)                         │   │
│  │ • ConferenceAlerts.com - Multi-discipline (10000+)                  │   │
│  │ • AllConferences.com - Global events                                │   │
│  │ • opportunitiesforafricans.com - Funded opportunities               │   │
│  │ • scholarshipportal.com - Grants & fellowships                      │   │
│  │ Cost: $0 (just server time)                                         │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  TIER 2: FREE APIs (Secondary - 15% of data)                               │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ • Eventbrite API - Events & workshops (FREE: 1000 calls/day)        │   │
│  │ • grants.gov API - US government grants (FREE)                      │   │
│  │ • RSS Feeds - University announcement feeds                         │   │
│  │ Cost: $0                                                            │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  TIER 3: CURATED LINKS (Social - 10% of data)                              │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ • LinkedIn posts → Store link + preview → "View on LinkedIn"        │   │
│  │ • X/Twitter posts → Store link + preview → "View on X"              │   │
│  │ • Instagram posts → Store link + preview → "View on Instagram"      │   │
│  │ • YouTube videos → Embed or link → "Watch on YouTube"               │   │
│  │ • Blog articles → Store link + preview → "Read on [Blog]"           │   │
│  │ Cost: $0 (no API needed - just store URLs)                          │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  TIER 4: COMMUNITY (User-Generated - 5% of data)                           │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │ • Students submit conferences they found                            │   │
│  │ • Students share LinkedIn/X links                                   │   │
│  │ • University ambassadors contribute                                 │   │
│  │ Cost: $0 (incentivized with points/badges)                          │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.3 Curated Links System (LinkedIn, X, Instagram)

**How it works:**
```
┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│ Student finds    │────▶│ Submits to       │────▶│ Appears in feed  │
│ LinkedIn post    │     │ ConferenceHub    │     │ with preview     │
│ about ICML 2026  │     │                  │     │                  │
└──────────────────┘     └──────────────────┘     └──────────────────┘
                                                           │
                                                           ▼
                         ┌─────────────────────────────────────────────┐
                         │ 🔗 ICML 2026 Call for Papers               │
                         │ "Excited to announce ICML 2026..."         │
                         │ 📍 linkedin.com/posts/icml/...             │
                         │ 🏷️ ML • Vienna • Funded                   │
                         │ [💾 Save] [🔗 View on LinkedIn →]          │
                         └─────────────────────────────────────────────┘
                                                           │
                                                           ▼
                         User clicks → Opens LinkedIn in new tab
```

**What you store (NOT the content itself):**
```json
{
  "title": "ICML 2026 Call for Papers Now Open",
  "description": "Excited to announce that ICML 2026 submissions are now open...",
  "external_url": "https://linkedin.com/posts/icml-conference/123456",
  "source_platform": "LinkedIn",
  "thumbnail_url": "https://media.licdn.com/...",
  "field_of_study": "Machine Learning",
  "content_type": "Call-for-Papers",
  "tags": ["ICML", "ML", "Vienna", "Funded"],
  "is_verified": true
}
```

### 5.4 Legal Compliance

| Action | Legal? | Notes |
|--------|--------|-------|
| Store external link URL | ✅ Yes | URLs are not copyrighted |
| Store brief description | ✅ Yes | Fair use for preview |
| Redirect to original | ✅ Yes | Drives traffic to source |
| Scrape public pages | ✅ Yes | Respect robots.txt |
| Use official APIs | ✅ Yes | Within rate limits |
| Credit original source | ✅ Yes | Always show source |

### 5.5 Monthly Cost Estimate

| Item | Cost | Notes |
|------|------|-------|
| Server (scraping + hosting) | $20-50 | DigitalOcean/Linode |
| Meilisearch | $0-30 | Self-hosted or cloud |
| OpenAI API (categorization) | $20-50 | ~1000 items/day |
| Eventbrite API | $0 | Free tier sufficient |
| Social media links | $0 | Just storing URLs |
| **Total** | **$40-130/month** |

---

## 6. Development Phases (Manageable Implementation Tasks)

---

### 🚀 PHASE 1: Foundation & Backend Setup (Weeks 1-3)

**Goal:** Set up the Frappe backend, core data models, and basic API

#### Week 1: Project Initialization

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 1.1.1 | Initialize Frappe app in bench | High | 2 | ☐ |
| 1.1.2 | Configure hooks.py with app settings | High | 1 | ☐ |
| 1.1.3 | Set up project directory structure | High | 2 | ☐ |
| 1.1.4 | Create Conference DocType | High | 3 | ☐ |
| 1.1.5 | Create FieldOfStudy DocType | High | 1 | ☐ |
| 1.1.6 | Create StudentProfile DocType | High | 2 | ☐ |
| 1.1.7 | Create SavedConference DocType | Medium | 1 | ☐ |
| 1.1.8 | Create CuratedLink DocType | High | 2 | ☐ |
| 1.1.9 | Create DataSource DocType | Medium | 1 | ☐ |
| 1.1.10 | Run migrations & seed initial data | High | 2 | ☐ |

**Commands to Run:**
```bash
cd ~/frappe_bench
bench new-app conference_project
bench --site your-site.local install-app conference_project
bench --site your-site.local migrate
```

#### Week 2: Core API Development

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 1.2.1 | Create `/api/v1/conferences` - List conferences | High | 4 | ☐ |
| 1.2.2 | Create `/api/v1/conferences/{slug}` - Get details | High | 2 | ☐ |
| 1.2.3 | Create `/api/v1/conferences/search` - Search | High | 4 | ☐ |
| 1.2.4 | Create `/api/v1/fields` - List fields of study | Medium | 2 | ☐ |
| 1.2.5 | Create `/api/v1/auth/register` - Student signup | High | 3 | ☐ |
| 1.2.6 | Create `/api/v1/auth/login` - Student login | High | 2 | ☐ |
| 1.2.7 | Create `/api/v1/students/profile` - Get/Update profile | High | 3 | ☐ |
| 1.2.8 | Add JWT authentication middleware | High | 4 | ☐ |

#### Week 3: Advanced Features & Database Optimization

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 1.3.1 | Create `/api/v1/students/saved` - Save/Unsave conferences | High | 3 | ☐ |
| 1.3.2 | Create `/api/v1/conferences/featured` - Featured list | Medium | 2 | ☐ |
| 1.3.3 | Create `/api/v1/conferences/closing-soon` - Deadline alerts | High | 2 | ☐ |
| 1.3.4 | Add database indexes for performance | High | 2 | ☐ |
| 1.3.5 | Set up Meilisearch integration | High | 4 | ☐ |
| 1.3.6 | Create API documentation (OpenAPI/Swagger) | Medium | 3 | ☐ |
| 1.3.7 | Write unit tests for APIs | Medium | 4 | ☐ |
| 1.3.8 | Set up development environment docs | Low | 2 | ☐ |

**Phase 1 Deliverables:**
- ✅ Functional Frappe backend with CRUD operations
- ✅ Full REST API for conferences
- ✅ Student authentication system
- ✅ Meilisearch for fast search
- ✅ API documentation

---

### 🌐 PHASE 2: Web Frontend (Weeks 4-7)

**Goal:** Build React + Vite + Tailwind web app with Zapier-like CLI UX

#### Week 4: Frontend Project Setup

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 2.1.1 | Initialize Vite + React + TypeScript project | High | 2 | ☐ |
| 2.1.2 | Configure Tailwind CSS | High | 1 | ☐ |
| 2.1.3 | Set up project folder structure (command pattern) | High | 2 | ☐ |
| 2.1.4 | Install dependencies (React Router, Zustand, Axios) | High | 1 | ☐ |
| 2.1.5 | Create base UI components (Button, Card, Input, Badge) | High | 6 | ☐ |
| 2.1.6 | Set up API service layer | High | 3 | ☐ |
| 2.1.7 | Configure environment variables | Medium | 1 | ☐ |
| 2.1.8 | Set up ESLint + Prettier | Low | 1 | ☐ |

**Initialize Commands:**
```bash
npm create vite@latest conference-web -- --template react-ts
cd conference-web
npm install tailwindcss postcss autoprefixer
npm install react-router-dom zustand axios @tanstack/react-query
npm install lucide-react clsx tailwind-merge
npx tailwindcss init -p
```

#### Week 5: Core Pages - Discovery Experience

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 2.2.1 | Create Home/Discover page with conference feed | High | 6 | ☐ |
| 2.2.2 | Build smart search bar (CLI-like input) | High | 8 | ☐ |
| 2.2.3 | Create filter chips (Sponsored/Field/Location) | High | 4 | ☐ |
| 2.2.4 | Build ConferenceCard component (ride-hailing style) | High | 4 | ☐ |
| 2.2.5 | Create Conference Detail page | High | 6 | ☐ |
| 2.2.6 | Add infinite scroll/pagination | Medium | 3 | ☐ |
| 2.2.7 | Build "Closing Soon" section | Medium | 3 | ☐ |
| 2.2.8 | Create "Featured" carousel | Medium | 3 | ☐ |

**Smart Search Bar UX (Zapier-like):**
```
┌─────────────────────────────────────────────────────────────┐
│ 🔍 Try: "funded CS conference europe" or "ML workshop USA" │
└─────────────────────────────────────────────────────────────┘

User types: "ml conference germany phd funded"
│
├─ Parser extracts:
│  ├─ field: "machine learning"
│  ├─ type: "conference"
│  ├─ location: "germany"
│  ├─ level: "phd"
│  └─ sponsorship: "funded"
│
└─ Shows filtered results instantly
```

#### Week 6: Authentication & User Features

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 2.3.1 | Create Login page | High | 3 | ☐ |
| 2.3.2 | Create Register page (with university field) | High | 4 | ☐ |
| 2.3.3 | Implement JWT auth flow with token refresh | High | 4 | ☐ |
| 2.3.4 | Create Profile page | High | 4 | ☐ |
| 2.3.5 | Build Preferences/Settings page | Medium | 4 | ☐ |
| 2.3.6 | Create Saved Conferences page | High | 3 | ☐ |
| 2.3.7 | Add save/unsave functionality to cards | High | 2 | ☐ |
| 2.3.8 | Create auth context & protected routes | High | 3 | ☐ |

#### Week 7: Polish & Responsive Design

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 2.4.1 | Mobile responsive layout for all pages | High | 6 | ☐ |
| 2.4.2 | Add loading states & skeletons | Medium | 3 | ☐ |
| 2.4.3 | Implement error handling & toasts | Medium | 2 | ☐ |
| 2.4.4 | Add empty states for lists | Medium | 2 | ☐ |
| 2.4.5 | Create 404 page | Low | 1 | ☐ |
| 2.4.6 | Implement dark mode toggle | Low | 3 | ☐ |
| 2.4.7 | Add share functionality (copy link, social) | Medium | 3 | ☐ |
| 2.4.8 | Performance optimization (lazy loading, code splitting) | Medium | 4 | ☐ |

**Phase 2 Deliverables:**
- ✅ Fully functional web app
- ✅ Ride-hailing style discovery experience
- ✅ Smart CLI-like search
- ✅ User authentication & profiles
- ✅ Mobile responsive design

---

### 📱 PHASE 3: Mobile App with NativeWind (Weeks 8-11)

**Goal:** Build React Native mobile app with Tailwind styling via NativeWind

#### Week 8: Mobile Project Setup

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 3.1.1 | Initialize Expo + React Native project | High | 2 | ☐ |
| 3.1.2 | Configure NativeWind (Tailwind for RN) | High | 3 | ☐ |
| 3.1.3 | Set up Expo Router for navigation | High | 2 | ☐ |
| 3.1.4 | Configure project structure | High | 2 | ☐ |
| 3.1.5 | Create base NativeWind components (Button, Card) | High | 6 | ☐ |
| 3.1.6 | Set up API service layer (shared with web) | High | 3 | ☐ |
| 3.1.7 | Configure environment variables | Medium | 1 | ☐ |
| 3.1.8 | Set up secure storage for tokens | High | 2 | ☐ |

**Initialize Commands:**
```bash
npx create-expo-app conference-mobile -t tabs
cd conference-mobile
npm install nativewind tailwindcss
npm install @react-native-async-storage/async-storage
npm install expo-secure-store
npx tailwindcss init
```

**NativeWind Configuration:**
```javascript
// tailwind.config.js
module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}"],
  presets: [require("nativewind/preset")],
  theme: {
    extend: {
      colors: {
        primary: "#4F46E5",
        sponsored: "#10B981",
      },
    },
  },
};
```

#### Week 9: Core Mobile Screens

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 3.2.1 | Build Discover (Home) tab - conference feed | High | 6 | ☐ |
| 3.2.2 | Create ConferenceCard (swipeable, ride-hailing style) | High | 4 | ☐ |
| 3.2.3 | Build Search tab with filters | High | 6 | ☐ |
| 3.2.4 | Create swipeable quick filter chips | High | 3 | ☐ |
| 3.2.5 | Build Conference Detail screen | High | 5 | ☐ |
| 3.2.6 | Create Saved tab | High | 3 | ☐ |
| 3.2.7 | Add pull-to-refresh | Medium | 2 | ☐ |
| 3.2.8 | Implement infinite scroll | Medium | 2 | ☐ |

**Ride-Hailing Style UI:**
```
┌────────────────────────────────────────┐
│ 🎓 ConferenceHub        [Filter] [🔔] │
├────────────────────────────────────────┤
│ ┌────────────────────────────────────┐ │
│ │ 🔍 Where to next?                  │ │
│ │    Search conferences...            │ │
│ └────────────────────────────────────┘ │
│                                        │
│ [🎁 Sponsored] [🇪🇺 Europe] [💻 CS]  │
│                                        │
│ ┌────────────────────────────────────┐ │
│ │ ⭐ ICML 2026                       │ │
│ │ 🎁 Fully Sponsored • Vienna        │ │
│ │ ⏰ Deadline: Feb 15, 2026          │ │
│ │ [Save] [Apply →]                   │ │
│ └────────────────────────────────────┘ │
│                                        │
│ ┌────────────────────────────────────┐ │
│ │ NeurIPS 2026                       │ │
│ │ 🎁 Registration Waiver • Online     │ │
│ │ ⏰ Deadline: Mar 1, 2026           │ │
│ └────────────────────────────────────┘ │
└────────────────────────────────────────┘
```

#### Week 10: Authentication & Profile

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 3.3.1 | Create Login screen | High | 3 | ☐ |
| 3.3.2 | Create Register screen | High | 4 | ☐ |
| 3.3.3 | Implement secure token storage | High | 3 | ☐ |
| 3.3.4 | Build Profile tab | High | 4 | ☐ |
| 3.3.5 | Create Settings screen | Medium | 3 | ☐ |
| 3.3.6 | Add biometric authentication option | Low | 3 | ☐ |
| 3.3.7 | Implement auth state persistence | High | 2 | ☐ |
| 3.3.8 | Create onboarding flow | Medium | 4 | ☐ |

#### Week 11: Push Notifications & Polish

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 3.4.1 | Set up Firebase Cloud Messaging | High | 4 | ☐ |
| 3.4.2 | Implement push notification handlers | High | 3 | ☐ |
| 3.4.3 | Create deadline reminder notifications | High | 3 | ☐ |
| 3.4.4 | Add haptic feedback | Low | 1 | ☐ |
| 3.4.5 | Implement deep linking | Medium | 3 | ☐ |
| 3.4.6 | Add app icons and splash screen | Medium | 2 | ☐ |
| 3.4.7 | Performance optimization | Medium | 4 | ☐ |
| 3.4.8 | Test on iOS and Android devices | High | 4 | ☐ |

**Phase 3 Deliverables:**
- ✅ React Native app with NativeWind
- ✅ Ride-hailing style discovery UX
- ✅ Push notifications for deadlines
- ✅ iOS and Android compatibility

---

### 👥 PHASE 4: Community Features (Weeks 12-14)

**Goal:** Build features that help reach more students through virality

#### Week 12: Referral System

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 4.1.1 | Create Referral DocType in backend | High | 2 | ☐ |
| 4.1.2 | Build referral code generation API | High | 2 | ☐ |
| 4.1.3 | Create referral tracking API | High | 3 | ☐ |
| 4.1.4 | Build referral landing page (web) | High | 4 | ☐ |
| 4.1.5 | Create "Invite Friends" screen (mobile) | High | 3 | ☐ |
| 4.1.6 | Implement share to WhatsApp/SMS | High | 3 | ☐ |
| 4.1.7 | Create referral rewards system | Medium | 4 | ☐ |
| 4.1.8 | Build referral dashboard in profile | Medium | 3 | ☐ |

**Referral Flow:**
```
Student A shares link ──▶ Friend clicks ──▶ Friend signs up
                                                    │
                                                    ▼
                           Student A gets points ◀─┘
                                   │
                                   ▼
                           Unlock premium features
```

#### Week 13: Experience Sharing & Reviews

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 4.2.1 | Create CommunityPost DocType | High | 2 | ☐ |
| 4.2.2 | Create ConferenceReview DocType | High | 2 | ☐ |
| 4.2.3 | Build Community feed API | High | 4 | ☐ |
| 4.2.4 | Create Community tab (mobile) | High | 5 | ☐ |
| 4.2.5 | Build post creation screen | High | 4 | ☐ |
| 4.2.6 | Add image upload support | Medium | 3 | ☐ |
| 4.2.7 | Implement likes and comments | Medium | 4 | ☐ |
| 4.2.8 | Create review submission flow | High | 4 | ☐ |

#### Week 14: Social Sharing & Growth Tools

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 4.3.1 | Create shareable conference cards (images) | High | 4 | ☐ |
| 4.3.2 | Implement Instagram Stories sharing | Medium | 3 | ☐ |
| 4.3.3 | Add LinkedIn sharing | Medium | 2 | ☐ |
| 4.3.4 | Create Twitter/X sharing | Medium | 2 | ☐ |
| 4.3.5 | Build Discord bot for conference alerts | Low | 6 | ☐ |
| 4.3.6 | Create email digest templates | Medium | 4 | ☐ |
| 4.3.7 | Implement university ambassador program backend | Low | 4 | ☐ |
| 4.3.8 | Add gamification badges | Low | 4 | ☐ |

**Phase 4 Deliverables:**
- ✅ Viral referral system
- ✅ Community experience sharing
- ✅ Conference reviews
- ✅ Social media sharing tools

---

### 🤖 PHASE 5: Data Ingestion & AI (Weeks 15-17)

**Goal:** Populate platform with conferences via scraping and AI categorization

#### Week 15: Scraper Framework

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 5.1.1 | Design scraper architecture | High | 3 | ☐ |
| 5.1.2 | Create DataSource DocType | High | 2 | ☐ |
| 5.1.3 | Build base scraper class | High | 4 | ☐ |
| 5.1.4 | Implement robots.txt compliance checker | High | 2 | ☐ |
| 5.1.5 | Create data normalization pipeline | High | 4 | ☐ |
| 5.1.6 | Build duplicate detection algorithm | High | 4 | ☐ |
| 5.1.7 | Set up scheduled background jobs | High | 3 | ☐ |
| 5.1.8 | Create scraper monitoring dashboard | Medium | 3 | ☐ |

**Target Data Sources:**
| Source | Type | Focus |
|--------|------|-------|
| WikiCFP | Scrape | CS Conferences |
| Conference Alerts | API/Scrape | Multi-discipline |
| Eventbrite | API | General events |
| opportunitiesforyouth.org | Scrape | Funded opportunities |
| scholarshipportal.com | Scrape | Funded conferences |
| grants.gov | API | US grants |

#### Week 16: Source Integration

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 5.2.1 | Implement WikiCFP scraper | High | 4 | ☐ |
| 5.2.2 | Implement Conference Alerts scraper | High | 4 | ☐ |
| 5.2.3 | Implement Eventbrite API client | Medium | 4 | ☐ |
| 5.2.4 | Implement opportunitiesforyouth scraper | Medium | 4 | ☐ |
| 5.2.5 | Implement scholarshipportal scraper | Medium | 4 | ☐ |
| 5.2.6 | Create manual submission form for conferences | Medium | 3 | ☐ |
| 5.2.7 | Build data validation pipeline | High | 3 | ☐ |
| 5.2.8 | Test and verify 500+ conferences ingested | High | 4 | ☐ |

#### Week 17: AI Integration

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 5.3.1 | Set up OpenAI API integration | High | 2 | ☐ |
| 5.3.2 | Build field-of-study classifier | High | 4 | ☐ |
| 5.3.3 | Create sponsorship type detector | High | 4 | ☐ |
| 5.3.4 | Implement deadline extractor | High | 3 | ☐ |
| 5.3.5 | Build eligibility summarizer | Medium | 3 | ☐ |
| 5.3.6 | Create human review queue for edge cases | Medium | 4 | ☐ |
| 5.3.7 | Add confidence scoring | Medium | 2 | ☐ |
| 5.3.8 | Test AI accuracy (target 90%+) | High | 4 | ☐ |

**Phase 5 Deliverables:**
- ✅ 1000+ conferences in database
- ✅ Automated daily ingestion
- ✅ AI-powered categorization (90%+ accuracy)

---

### 🔔 PHASE 6: Notifications & Alerts (Weeks 18-19)

**Goal:** Keep students engaged with timely notifications

#### Week 18: Notification Infrastructure

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 6.1.1 | Create Notification DocType | High | 2 | ☐ |
| 6.1.2 | Build notification service | High | 4 | ☐ |
| 6.1.3 | Implement preference-based matching | High | 5 | ☐ |
| 6.1.4 | Create deadline reminder scheduler | High | 4 | ☐ |
| 6.1.5 | Set up email notification service | High | 4 | ☐ |
| 6.1.6 | Integrate FCM for push notifications | High | 4 | ☐ |
| 6.1.7 | Build notification preferences API | Medium | 3 | ☐ |
| 6.1.8 | Create notification center UI (web + mobile) | High | 4 | ☐ |

#### Week 19: Smart Alerts

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 6.2.1 | Implement "New match" alerts | High | 3 | ☐ |
| 6.2.2 | Create "Deadline in X days" alerts | High | 3 | ☐ |
| 6.2.3 | Build "Popular in your field" alerts | Medium | 3 | ☐ |
| 6.2.4 | Add "Conference updated" alerts | Medium | 2 | ☐ |
| 6.2.5 | Create weekly digest email | Medium | 4 | ☐ |
| 6.2.6 | Implement notification batching | Medium | 3 | ☐ |
| 6.2.7 | Add mute/snooze options | Low | 2 | ☐ |
| 6.2.8 | Build analytics for notification engagement | Low | 3 | ☐ |

**Phase 6 Deliverables:**
- ✅ Multi-channel notifications (push, email, in-app)
- ✅ Smart deadline reminders
- ✅ Preference-based matching alerts

---

### ✅ PHASE 7: Testing & Launch (Weeks 20-22)

**Goal:** Ensure quality and prepare for launch

#### Week 20: Testing

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 7.1.1 | Write unit tests (80%+ coverage) | High | 8 | ☐ |
| 7.1.2 | Create integration tests | High | 6 | ☐ |
| 7.1.3 | Perform end-to-end testing | High | 6 | ☐ |
| 7.1.4 | Load testing (1000+ concurrent users) | High | 4 | ☐ |
| 7.1.5 | Security audit | High | 6 | ☐ |
| 7.1.6 | Accessibility audit (WCAG 2.1) | Medium | 4 | ☐ |
| 7.1.7 | Cross-browser testing | Medium | 3 | ☐ |
| 7.1.8 | Mobile device testing (iOS + Android) | High | 4 | ☐ |

#### Week 21: Deployment Setup

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 7.2.1 | Set up production server | High | 4 | ☐ |
| 7.2.2 | Configure SSL/HTTPS | High | 2 | ☐ |
| 7.2.3 | Set up CI/CD pipeline | High | 6 | ☐ |
| 7.2.4 | Configure monitoring (Sentry, analytics) | High | 4 | ☐ |
| 7.2.5 | Set up database backups | High | 2 | ☐ |
| 7.2.6 | Configure CDN for static assets | Medium | 2 | ☐ |
| 7.2.7 | Prepare App Store submission | High | 4 | ☐ |
| 7.2.8 | Prepare Play Store submission | High | 4 | ☐ |

#### Week 22: Launch

| Task ID | Task | Priority | Est. Hours | Status |
|---------|------|----------|------------|--------|
| 7.3.1 | Beta launch with test users | High | 4 | ☐ |
| 7.3.2 | Fix critical bugs from beta | High | 8 | ☐ |
| 7.3.3 | Finalize documentation | Medium | 4 | ☐ |
| 7.3.4 | Create launch marketing materials | Medium | 4 | ☐ |
| 7.3.5 | Submit apps to stores | High | 2 | ☐ |
| 7.3.6 | Public launch | High | 2 | ☐ |
| 7.3.7 | Monitor launch metrics | High | 4 | ☐ |
| 7.3.8 | Set up support channels | Medium | 2 | ☐ |

**Phase 7 Deliverables:**
- ✅ Production deployment
- ✅ Apps in App Store & Play Store
- ✅ Public launch

---

## 6. Project Initialization Commands

### Backend (Frappe)
```bash
# Navigate to bench
cd ~/frappe_bench

# Create app (if not exists)
bench new-app conference_project

# Install on site
bench --site your-site.local install-app conference_project

# Start development
bench start
```

### Web Frontend
```bash
# Create project
npm create vite@latest conference-web -- --template react-ts
cd conference-web

# Install Tailwind
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

# Install dependencies
npm install react-router-dom zustand axios @tanstack/react-query
npm install lucide-react clsx tailwind-merge
npm install -D @types/node

# Start dev server
npm run dev
```

### Mobile App (NativeWind)
```bash
# Create Expo project
npx create-expo-app conference-mobile -t tabs
cd conference-mobile

# Install NativeWind
npm install nativewind
npm install -D tailwindcss

# Initialize Tailwind
npx tailwindcss init

# Install other deps
npm install @react-native-async-storage/async-storage
npm install expo-secure-store
npm install @tanstack/react-query axios

# Start dev
npx expo start
```

---

## 7. API Endpoints (Student-Focused)

### Conferences
```
GET    /api/v1/conferences                    # List conferences (paginated, filtered)
GET    /api/v1/conferences/{slug}             # Get conference details
GET    /api/v1/conferences/featured           # Featured/highlighted conferences
GET    /api/v1/conferences/closing-soon       # Conferences with approaching deadlines
GET    /api/v1/conferences/sponsored          # Fully sponsored only
POST   /api/v1/conferences/submit             # Submit new conference (admin/user)
```

### Search
```
GET    /api/v1/search                         # Smart search (CLI-like parsing)
GET    /api/v1/search/suggestions             # Search autocomplete
GET    /api/v1/search/filters                 # Get available filter options
```

### Fields of Study
```
GET    /api/v1/fields                         # List all fields
GET    /api/v1/fields/{slug}/conferences      # Conferences by field
```

### Curated Links (LinkedIn, X, Instagram, Blogs)
```
GET    /api/v1/links                          # List curated links (paginated)
GET    /api/v1/links/{id}                     # Get link details
GET    /api/v1/links/platform/{platform}      # Filter by platform (linkedin/x/instagram)
POST   /api/v1/links/submit                   # Submit a new link (community)
POST   /api/v1/links/{id}/click               # Track click (then redirect)
GET    /api/v1/links/trending                 # Most clicked/saved links
```

### Student
```
POST   /api/v1/auth/register                  # Student registration
POST   /api/v1/auth/login                     # Student login
POST   /api/v1/auth/verify-email              # Verify .edu email
GET    /api/v1/students/profile               # Get profile
PUT    /api/v1/students/profile               # Update profile
PUT    /api/v1/students/preferences           # Update preferences
```

### Saved Conferences
```
GET    /api/v1/students/saved                 # Get saved conferences
POST   /api/v1/students/saved                 # Save a conference
DELETE /api/v1/students/saved/{id}            # Remove saved conference
```

### Community
```
GET    /api/v1/community/posts                # Get community posts
POST   /api/v1/community/posts                # Create post
GET    /api/v1/community/posts/{id}           # Get post details
POST   /api/v1/community/posts/{id}/like      # Like a post
POST   /api/v1/community/posts/{id}/comment   # Comment on post
```

### Reviews
```
GET    /api/v1/conferences/{slug}/reviews     # Get conference reviews
POST   /api/v1/conferences/{slug}/reviews     # Submit review
```

### Referrals
```
GET    /api/v1/referrals/code                 # Get user's referral code
GET    /api/v1/referrals/stats                # Get referral statistics
POST   /api/v1/referrals/verify               # Verify referral code
```

### Notifications
```
GET    /api/v1/notifications                  # Get user notifications
PUT    /api/v1/notifications/{id}/read        # Mark as read
PUT    /api/v1/notifications/read-all         # Mark all as read
PUT    /api/v1/notifications/preferences      # Update notification preferences
```

---

## 8. Community Growth Strategy

### How to Reach More Students

```
┌─────────────────────────────────────────────────────────────────────┐
│                      STUDENT ACQUISITION CHANNELS                    │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  1. ORGANIC (Free)                                                  │
│     ├── SEO: "funded conference 2026", "CS conference for students" │
│     ├── Social: TikTok/Instagram Reels showing conference tips      │
│     ├── Reddit: r/GradSchool, r/PhD, r/cscareerquestions            │
│     ├── Discord: Student servers, field-specific communities        │
│     └── Word of mouth: Referral program                             │
│                                                                     │
│  2. PARTNERSHIPS (Low Cost)                                         │
│     ├── University Career Centers                                   │
│     ├── Student Organizations (ACM, IEEE chapters)                  │
│     ├── Research Labs & Departments                                 │
│     └── Conference Organizers (cross-promotion)                     │
│                                                                     │
│  3. COMMUNITY (Built-in Virality)                                   │
│     ├── Experience sharing → Friends want to attend too             │
│     ├── Referral rewards → Unlock premium features                  │
│     ├── University leaderboards → Campus competition                │
│     └── Shareable "I got accepted!" cards                           │
│                                                                     │
│  4. CONTENT MARKETING                                               │
│     ├── "How I got into [Conference] as a student" blog posts       │
│     ├── Email newsletter: Weekly funded opportunities               │
│     ├── YouTube: Conference experience vlogs (partnered)            │
│     └── Podcast: Interviews with researchers                        │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

### Virality Features

| Feature | Description | Viral Coefficient |
|---------|-------------|-------------------|
| **Referral Code** | "Invite 3 friends, unlock premium" | 1.3x |
| **Share Card** | Beautiful conference countdown card for stories | 1.2x |
| **Acceptance Posts** | "I got into ICML!" shareable card | 1.5x |
| **University Rankings** | "MIT is #1 this month" - campus FOMO | 1.4x |
| **Experience Stories** | User-generated content from conferences | 1.2x |

---

## 9. Success Metrics (Student-Focused KPIs)

### MVP Launch (Week 22)
- [ ] 1,000+ conferences in database
- [ ] 500+ sponsored/funded opportunities
- [ ] 5+ active data sources
- [ ] < 2 second page load
- [ ] Working web + mobile apps
- [ ] Basic search & filtering

### 1 Month Post-Launch
- [ ] 500+ registered students
- [ ] 50+ saved conferences per active user
- [ ] 10+ community posts
- [ ] 3+ reviews submitted
- [ ] 20% week-over-week growth

### 3 Months Post-Launch
- [ ] 5,000+ registered students
- [ ] 10,000+ conferences indexed
- [ ] 500+ community posts
- [ ] 100+ referrals completed
- [ ] Mobile apps in stores
- [ ] 30% monthly active users

### 6 Months Post-Launch
- [ ] 20,000+ registered students
- [ ] 50,000+ conferences indexed
- [ ] 2,000+ community posts
- [ ] 50+ universities represented
- [ ] User retention > 40%
- [ ] NPS score > 50

---

## 10. Risk Assessment & Mitigation

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Data source blocking scrapers | High | Medium | Multiple sources, API preference, respectful scraping |
| Low student adoption | High | Medium | Focus on sponsored conferences, referral program |
| AI categorization inaccuracy | Medium | Medium | Human review queue, continuous model improvement |
| Scope creep | High | High | Strict MVP definition, phase-gated development |
| Performance at scale | High | Low | Load testing, caching, horizontal scaling |
| Mobile app store rejection | Medium | Low | Follow platform guidelines, early review |
| Community spam/abuse | Medium | Medium | Moderation tools, report system, verified students |

---

## 11. Team & Resource Requirements

### Minimum Viable Team (Solo/Small Team)

| Role | Effort | Notes |
|------|--------|-------|
| Full Stack Developer | 100% | Frappe backend + React frontend |
| Part-time Designer | 20% | UI/UX, marketing materials |
| Part-time QA | 10% | Testing, feedback collection |

### Recommended Team (Faster Delivery)

| Role | Count | Responsibility |
|------|-------|----------------|
| Project Lead | 1 | Architecture, coordination |
| Backend Developer | 1 | Frappe, APIs, scraping |
| Frontend Developer | 1 | React web, React Native mobile |
| DevOps/SRE | 0.5 | Infrastructure, CI/CD |
| Designer | 0.5 | UI/UX, branding |

### Infrastructure Budget (Estimated Monthly)

| Service | Estimated Cost | Notes |
|---------|----------------|-------|
| Frappe Cloud / VPS | $50-150 | 2GB+ RAM server |
| MariaDB | Included | Part of Frappe Cloud or self-hosted |
| Meilisearch | $30-50 | Cloud or self-hosted |
| Redis | $0-30 | Often included with hosting |
| OpenAI API | $50-150 | For AI categorization |
| Firebase (FCM) | $0-25 | Free tier usually sufficient |
| Domain + SSL | $15 | Annual |
| **Total** | **$150-400/month** |

---

## 12. Future Roadmap (Post-MVP)

### Version 2.0 (Month 4-6)
- [ ] AI-generated conference summaries
- [ ] Calendar integration (Google, Apple, Outlook)
- [ ] Application deadline reminders via WhatsApp
- [ ] Conference comparison tool

### Version 3.0 (Month 7-9)
- [ ] Multi-language support (Spanish, French, Chinese)
- [ ] Application tracking within app
- [ ] Recommendation engine ("Students like you attended...")
- [ ] Mentor matching for conference prep

### Version 4.0 (Month 10-12)
- [ ] Conference organizer portal
- [ ] Premium features (early alerts, exclusive opportunities)
- [ ] University partnerships dashboard
- [ ] Analytics for research departments

---

## 13. Appendix

### A. Glossary

| Term | Definition |
|------|------------|
| Fully Sponsored | All costs (travel, accommodation, registration) covered |
| Partially Sponsored | Some costs covered, typically registration only |
| Registration Waiver | Only registration fee waived |
| Not Sponsored | No financial support provided |
| NativeWind | Tailwind CSS implementation for React Native |
| CLI UX | Command-line-interface style user interaction |

### B. Reference Links

- Frappe Documentation: https://frappeframework.com/docs
- React Native: https://reactnative.dev/
- NativeWind: https://www.nativewind.dev/
- Tailwind CSS: https://tailwindcss.com/
- Expo: https://docs.expo.dev/
- Meilisearch: https://www.meilisearch.com/docs
- OpenAI API: https://platform.openai.com/docs/

### C. Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2026-01-08 | - | Initial draft |
| 2.0 | 2026-01-30 | - | Complete rewrite: Student-focused, NativeWind, Community features, Phased tasks |
| 2.1 | 2026-01-30 | - | Added CuratedLink system for LinkedIn/X/Instagram, Data Collection Strategy |

---

**Document Status:** Ready for Development  
**Total Estimated Time:** 22 weeks  
**Next Step:** Execute Phase 1, Week 1 tasks

---

## Quick Start Checklist

```
[ ] Phase 1, Week 1: Backend Setup
    [ ] Task 1.1.1: Initialize Frappe app
    [ ] Task 1.1.2: Configure hooks.py
    [ ] Task 1.1.3: Set up directory structure
    [ ] Task 1.1.4: Create Conference DocType
    [ ] Task 1.1.5: Create FieldOfStudy DocType
    [ ] Task 1.1.6: Create StudentProfile DocType
    [ ] Task 1.1.7: Create SavedConference DocType
    [ ] Task 1.1.8: Create CuratedLink DocType (for LinkedIn/X/Instagram links)
    [ ] Task 1.1.9: Create DataSource DocType (for scraper management)
    [ ] Task 1.1.10: Run migrations & seed data
```

**Ready to start? Run:**
```bash
cd ~/frappe_bench
bench new-app conference_project
```
