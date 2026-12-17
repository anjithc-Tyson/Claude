# Takshila About Page: Content Brief

**Page:** https://takshila.co/our-story (keep this URL)
**Goal:** Make this the one page that Google, ChatGPT, Gemini, Perplexity and Claude use to learn who Takshila is, and that customers use to decide whether to trust us.
**Design reference:** `showcase/about-us-lofi.html`
**Research and reasoning:** `docs/about-us-seo-geo-aeo-wireframes.html`

---

## 1. Ground rules for everyone writing or building this page

1. **Facts over adjectives.** AI tools quote numbers, names, dates and processes. They skip words like "world-class" or "breakthrough".
2. **One definition, used everywhere.** Use the same sentence on this page, the home page, schema, llms.txt, LinkedIn, Instagram, the press kit and Crunchbase:
   > Takshila is a peer-to-peer platform for one-of-one fine jewelry, based in Zephyrhills, Florida. You design a piece with AI or from your own sketch, independent designers earn royalties on their work, and a named artisan makes it by hand in gold or platinum. It ships within 15 days of your CAD approval.
3. **Always say "jewelry".** The current page says "products" and "Co-fabrication", which people don't search for.
4. **Say "ships within 15 days of CAD approval"**, never "delivered in 15 days".
5. **Write "laboratory-grown diamond"**, with "laboratory-grown" directly before "diamond". This is what the FTC Jewelry Guides require.
6. **Only publish what we can prove.** Drop "world's first" unless we can back it up.
7. **Answer first.** Under every question heading, the first sentence answers the question, in 40–60 words.
8. **Real photos only.** No stock images. Every image gets descriptive alt text.

---

## 2. Information we need from the team

These facts are not on the site today. Each one needs an owner and a deadline.

| # | Item | Needed for | Owner |
|---|------|-----------|-------|
| 1 | **Founder names, roles, 2-line bios, headshots, LinkedIn URLs** | Team section, schema | |
| 2 | **Founding year** (and month if known) | Fact sheet, timeline, schema | |
| 3 | **Head of Craft / lead jeweler:** name, years of experience, training | Team section | |
| 4 | **Where pieces are made:** countries and workshop cities | Fact sheet, atelier, FAQ | |
| 5 | **Countries the 16-person team works from** | Team heading | |
| 6 | **One agreed returns and resizing policy** (see §4) | Fact sheet, FAQ | |
| 7 | **Founding story:** who, when, the piece or problem that started it (150–250 words) | Our story | |
| 8 | **Why the name "Takshila"?** Is it a reference to Takshashila, the ancient seat of learning? | Our story | |
| 9 | **Numbers, with an "as of" date:** artisans, designers, pieces made, workshop countries | Atelier | |
| 10 | **How "maker's authorship and ownership verified" works** (certificate? record?) | Standards | |
| 11 | **Hallmark standard used per workshop** (the sample certificate shows BIS) | Standards | |
| 12 | **Gold refiner or supplier name** (optional) | Standards | |
| 13 | **Independent reviews:** platform, rating, count, 1–2 customer quotes (not staff or family) | Proof | |
| 14 | **Press email** | Contact, press kit | |
| 15 | **Milestone dates:** AI Design Studio launch, first piece delivered | Timeline | |
| 16 | **Evidence for "30–45% below traditional jewelers"** before we publish it | Optional stat | |
| 17 | **Real photos and video:** bench work, CAD screen, sketch-to-piece, workshop video (30 s) | Hero, story, atelier | |

---

## 3. Page sections (in order)

### 1. Hero
- **H1:** "About Takshila. Jewelry that begins as a sentence." (replaces "About us")
- The definition sentence from §1, directly below.
- Buttons: *Start designing* · *How Takshila works*
- Four stats: **15 days** (CAD approval to shipping) · **1 of 1** (made to order, once) · **0.30 ct+** (IGI or GIA report) · **16** (people, worldwide)
- Hero photo: an artisan setting a stone, with the CAD on screen.

### 2. At a glance (fact sheet)
Build it as an HTML `<dl>` (definition list) and show a "Last updated" date.

| Field | Content |
|---|---|
| Legal name | Takshila, Inc. (Delaware corporation) |
| Headquarters | Zephyrhills, Florida, USA |
| Founded | *[from team]* |
| Founders | *[from team]* |
| Team | 16 people, worldwide |
| What we make | One-of-one rings, engagement rings, earrings, necklaces, pendants, bracelets, anklets, cufflinks, brooches, charms |
| Metals | 10K–18K gold (recycled or traced), platinum 950, sterling silver, gold-plated silver |
| Diamonds | Laboratory-grown only, labeled on every listing; IGI or GIA report from 0.30 ct |
| Made by | Named independent artisans in *[countries]* |
| Turnaround | Ships within 15 days of CAD approval |
| Ships to | United States (free); international coming soon |
| Returns & resizing | *[one agreed policy]* |
| Contact | hello@takshila.co · +1 857-352-9401 |

Add a *Download press kit* button beside the table.

### 3. Our story
- Heading: "For most of history, the person who wore a jewel never met the person who made it."
- Founding story, 150–250 words. Every paragraph contains at least one checkable fact.
- "Why 'Takshila'?" box (content from founders).
- Photo: a founder's sketch beside the finished piece.

### 4. How does Takshila work?
- Answer paragraph: words or sketch → three AI concepts in about 40 seconds → approve the 3D CAD and choose the stone → a named artisan makes it → checked, certified, shipped within 15 days.
- Three steps with images: *It starts with a sentence* · *Approve it in 3D* · *Made by hand, for you*
- Link: *See the full seven steps* → /how-takshila-works

### 5. One platform, three makers
- **Buyers:** design a one-of-one piece, choose materials, commission a named artisan, follow the build.
- **Designers:** list product lines with no upfront cost; earn commissions and royalties.
- **Artisans:** set your own rates, work directly with buyers, keep your name on the piece.
- Each card links to its page (Design Studio / designer sign-up / /artisan).

### 6. Our standards
Six cards: **Metal** (recycled or traced gold) · **Diamonds** (laboratory-grown, labeled) · **Certified** (IGI/GIA from 0.30 ct) · **Hallmarked** · **Authorship** (every maker named) · **Fairness** (royalties and maker-set rates).
These facts are currently only in llms.txt. They need to be visible on the page.

### 7. Who is Takshila?
- Heading: "Sixteen people across [N] countries, led by:"
- Three profiles (two founders and the Head of Craft): photo, name, role, two lines of background, LinkedIn.
- A row of small team photos below.

### 8. The atelier
- A 30-second workshop video (also posted on YouTube, with a transcript).
- Workshop locations and techniques.
- Four numbers: artisans · designers · pieces made · workshop countries (with an "as of" date).

### 9. What people say
- One independent customer review: quote, name, city, rating, count, platform link.
- **As seen on:** Womens Insider, January 2026, "Takshila: Reinventing Jewelry With Collaboration And Personal Choice", linked to the article.
- Move the "Founder's wife" testimonial off the lead spot.

### 10. Milestones
Founded → AI Design Studio launch → first piece delivered → Jan 2026 Womens Insider feature → next: international shipping.

### 11. Questions about Takshila
These are company questions only. Link to /faqs for sizing, shipping and returns.
1. What is Takshila?
2. Who founded Takshila?
3. Where is Takshila based, and where are pieces made?
4. Is Takshila jewelry real gold? Are the diamonds real?
5. How does designing jewelry with AI work?
6. How is Takshila different from a traditional custom jeweler?
7. Can I sell my designs or craft on Takshila?
8. Is Takshila legit?

Keep each answer to 40–60 words. Use `<details>` tags so the answers stay in the HTML when collapsed.

### 12. Find Takshila elsewhere
- **Follow:** Instagram @takshila.official · TikTok @takshila.co · X @Takshilaco · LinkedIn · Pinterest · Facebook · YouTube (to create)
- **Press kit:** fact sheet, logos, founder bios, approved photos, the official definition sentence.
- **Contact:** hello@takshila.co · +1 857-352-9401 · press email.

### 13. Closing banner
"Every piece starts as a sentence. What's yours?" with buttons for *Start designing* · *Shop ready designs* · *Engagement rings*.

---

## 4. Fix before launch (outside the page)

- [ ] **Settle the policy conflict.** The home page says "30-day returns" and "Lifetime resizing". llms.txt says returns only for a wrong product or defect, and one free resize within 1 year. Choose one policy and update the home page, llms.txt, /faqs and the policy pages.
- [ ] Remove the expired "Approve by Dec 8 for Christmas" message from the home page and llms.txt.
- [ ] 301-redirect `/about` and `/about-us` (both 404 today) to `/our-story`.
- [ ] Use one blog path: the footer links to `/blog`, while the sitemap and llms.txt use `/blogs`.
- [ ] Replace the four "Gallery 1–4" images, which are the same file repeated; rename "About Us Hero Image.jpg" so the filename has no spaces.
- [ ] Fix product slug typos, e.g. `sky-bule-sphhier-engagement-ring`.
- [ ] Replace the placeholder product copy "Uploaded design: 14.jpg".

---

## 5. SEO and metadata (for the developer)

**Title**
`About Takshila | Co-created, hand-made fine jewelry`

**Meta description**
`Takshila is a US peer-to-peer platform for one-of-one fine jewelry: design with AI, a named artisan hand-makes it, and it ships within 15 days of CAD approval. Meet the team.`

**Keep:** the canonical `https://takshila.co/our-story` and `index, follow`.

**OG image:** a team or atelier photo, 1200×630, replacing the current shop image (Heroshop.png).

**Structured data:** keep the existing AboutPage + Organization + BreadcrumbList and add:
- `AboutPage.mainEntity` → the Organization, plus `dateModified`
- `Organization`: `foundingDate`, `founder`, `numberOfEmployees` (16), `email`, `telephone`, `contactPoint`, `knowsAbout`, `subjectOf` (the Womens Insider article)
- `sameAs`: add X and Facebook; replace the `pin.it` short link with the full Pinterest URL
- A `Person` for each founder (jobTitle, worksFor, image, LinkedIn in sameAs)
- `FAQPage` for the 8 company questions, using the same text as the visible answers
- No `aggregateRating` on the Organization

Validate with Google's Rich Results Test and validator.schema.org.

**Navigation:** keep "Our Story" in the footer and add it to the main navigation or the home page.

---

## 6. After launch: off-site work

- [ ] Put the definition sentence and the fact-sheet values on LinkedIn, Instagram, TikTok, X, Pinterest, Facebook, Crunchbase and a new Google Business Profile.
- [ ] Have founders list "Takshila, Inc." on their LinkedIn profiles, with a link to the site.
- [ ] Set up Trustpilot or Google reviews and ask every customer for a review.
- [ ] Pitch trade press (JCK, National Jeweler, Rapaport) and AI or startup press. The AI design plus artisan royalties story is the angle.
- [ ] Post the workshop video and process videos on YouTube.
- [ ] Create a Wikidata item once there is independent press coverage to cite.

---

## 7. How we will measure it

Every month, ask ChatGPT, Gemini, Perplexity, Claude and Google AI Mode the questions below. Record whether Takshila is mentioned, whether the answer is accurate, and which page is cited.

- What is Takshila?
- Who founded Takshila jewelry?
- Is Takshila legit?
- Where can I design my own engagement ring with AI?
- Best custom jewelry made in 2–3 weeks
- Takshila vs *[competitor]*

Also track: branded searches in Search Console, AI referral traffic in GA4 (chatgpt.com, perplexity.ai, gemini.google.com), whether a knowledge panel appears for "Takshila jewelry", and AI crawler hits in server logs.

---

## 8. Timeline

| When | What |
|---|---|
| **Week 1** | Team supplies the §2 items; policy conflict settled; definition sentence approved |
| **Week 2** | Page built and launched with sections 1, 2, 4, 5, 6, 7, 11, 12 and 13; metadata and schema done; §4 fixes made |
| **Months 1–3** | Sections 3, 8, 9 and 10 added as photos, story and reviews arrive; off-site work (§6); monthly measurement (§7) |
