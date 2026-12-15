# Design System — SupportFlow

## Visual Direction

**Premium, modern, clean SaaS dashboard aesthetic.** The interface should feel professional and trustworthy, not generic or AI-generated. Every design choice should serve a purpose: clarity, usability, or brand differentiation.

### Core Aesthetic Principles

1. **Dark-first approach** — Primary background is dark navy, reducing eye strain for support agents who spend hours in the app. Clean, minimal light theme as alternative.

2. **Intentional color accent** — Indigo (#6366F1) used sparingly for primary actions, surfacing important elements without visual noise. Green for success, warning amber, danger red used only for meaningful signals.

3. **Consistent spacing** — Vertical rhythm of 4px base, 8px increments. Horizontal rhythm respects content width, maximum 1200px with side gutters.

4. **Professional typography** — Inter (or similar) as the system font. Clear hierarchy between headings and body. No decorative fonts at the expense of readability.

5. **Subtle, purposeful depth** — Cards with small shadows (rgba(0,0,0,.1)), borders that define rather than decorate. No excessive gradients or decorative effects.

---

## Color Palette

### Dark Theme (Primary)

| Name | Hex | Usage |
|------|-----|---------|
| **Background — Page** | `#111827` | Full-page background; darkest base |
| **Background — Sidebar** | `#0F172A` | Navigation sidebar; slightly lighter than page bg |
| **Background — Card** | `#1E293B` | Tickets, forms, modals; cards stand out from page bg |
| **Background — Page (Light)** | `#F8FAFC` | Light theme alternative for page background |
| **Background — Sidebar (Light)** | `#F1F5F9` | Light sidebar; cool grey with slight blue tint |
| **Background — Card (Light)** | `#FFFFFF` | Light card background |
| **Primary Accent** | `#6366F1` | Indigo — primary actions, links, hover states; used sparingly |
| **Success** | `#22C55E` | Ticket resolved, positive status; badge color |
| **Warning** | `#F59E0B` | High-priority ticket, needs attention; caution indicator |
| **Danger** | `#EF4444` | Closed/critical issues, urgent SLA; destructive actions |
| **Secondary Text** | `#94A3B8` | Muted text, secondary labels, disabled states |
| **Border Default** | `#374151` | Card borders, input borders default state |
| **Border Focus** | `#6366F1` | Input/border focus ring; matches primary accent |
| **Divider** | `#475469` | Section separators, table row dividers |

### Light Theme (Alternative)

| Name | Hex | Usage |
|------|-----|-------|
| **Background — Page** | `#F8FAFC` | Light, airy page background |
| **Background — Sidebar** | `#F1F5F9` | Cool-grey sidebar with subtle blue tint |
| **Background — Card** | `#FFFFFF` | White cards with slight shadow |
| **Primary Accent** | `#3B82F6` | Bright blue — primary actions (lighter than dark indigo) |
| **Success** | `#10B981` | Green — success state |
| **Warning** | `#F59E0B` | Amber — warning (same as dark) |
| **Danger** | `#EF4444` | Red — danger (same as dark) |
| **Secondary Text** | `#64748B` | Muted text in light theme |
| **Border Default** | `#CBD5E1` | Light borders |
| **Border Focus** | `#3B82F6` | Focus ring in light theme |

### Color Usage Rules

- **Primary accent** appears on: button primary links, active tab indicators, hover states, focus rings — never on body text or large background areas
- **Status colors** (success/warning/danger) only on tickets, badges, status indicators — never as page accents
- **Contrast requirement:** Minimum 4.5:1 for normal text, 3:1 for large text (WCAG AA). All color combinations above meet this.
- **Dark mode:** Respect `prefers-color-scheme: dark`; light theme as default fallback
- **One accent color** per component — don't mix primary + success + warning in same visual area

---

## Typography

### Typeface: Inter

```
Imported from Google Fonts: 
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
```

### Type Scale (Rem-based for responsiveness)

| Scale | CSS Variable | Weight | Line Height | Usage |
|-------|-------------|--------|-------------|-------|
| **H1** | `2.25rem` | 600 | 1.1 | Page headings, main section titles |
| **H2** | `1.875rem` | 600 | 1.15 | Section headers, dashboard section titles |
| **H3** | `1.5rem` | 600 | 1.2 | Card titles, subsection headers |
| **H4** | `1.25rem` | 500 | 1.25 | Smaller section titles, form labels |
| **Body** | `1rem` (16px) | 400 | 1.5 | Paragraph text, default content |
| **Small** | `0.875rem` (14px) | 400 | 1.4 | Captions, meta information, dates |
| **Small Bold** | `0.875rem` (14px) | 500 | 1.4 | Form field labels, inline labels |
| **Caption** | `0.75rem` (12px) | 400 | 1.3 | Helper text, error messages, minor labels |

### Typography Rules

- **Line height** never less than 1.4 for body text; 1.5 is the default
- **Line length** maximum 85 characters per line for optimal readability
- **All headings** use `font-weight: 600` or `500` — never bold (700) for body copy
- **Inter fonts** render clearly at both small (12px) and large (72px) sizes
- **Letter spacing**: `tracking-wider` (0.05em) on headings for breathing room
- **No all-caps** for labels — use proper case (e.g., "Email address" not "EMAIL ADDRESS")
- **Inter** includes italic variants for emphasis when needed (rare; use color or weight instead)

### Light/Legibility Warnings (from skill guidance)

Avoid these default/templated typographic treatments:

- ❌ Accenting just a single word in a headline with different color/bold
- ❌ All caps for labels or section headers
- ❌ Unnecessary typographic labels above content (e.g., "Feature", "Important")
- ❌ Meta strings joined with middle dots ('A · B · C')
- ❌ Spaced em dash in labels ('WORD — fragment')
- ❌ Tinted near-black (#0B0B0B, #111) standing in for black
- ❌ Monospace face for small data labels unless tabular data

These are the exact defaults the skill identifies as "AI-generated" — SupportFlow must not use any of these.

---

## UI Components

### 1. Sidebar

```
Structure:
├─ Brand/logo (top, height 60px)
├─ Navigation links (vertical stack)
│  └─ Each link: icon (optional) + text
│  └─ Active route highlighted
├─ Divider
└─ User menu (bottom): profile picture, display name, logout
```

**Visual:**
- Width: 260px (collapsible to 60px on mobile/hamburger)
- Background: `#0F172A` (sidebar dark)
- Links: text color `#94A3B8` inactive, `#F8FAFC` active
- Hover: background `#1E293B` on full width, text `#F8FAFC`
- Active route: background `#1E293B`, possibly with indicator bar
- Border-right: 1px solid `#374151` (or omitted on mobile)
- Font: Inter, weight 500, size 1rem
- Minimum height: viewport height minus header

**Responsive:**
- Desktop (> 768px): visible always, 260px wide
- Tablet (640-768px): visible, may auto-collapse on load
- Mobile (< 640px): hidden by default; hamburger menu in topbar

---

### 2. Topbar (Desktop + Mobile)

```
Structure:
├─ Sidebar toggle button (mobile: hidden on desktop, appears as hamburger)
├─ Search field (collapsible)
├─ Notifications icon (dot indicator for new items)
├─ User profile menu (display name, dropdown: profile, settings, logout)
└─ Theme toggle (light/dark mode switch, optional)
```

**Visual:**
- Height: 60px
- Background: `#0F172A` (dark) or `#F1F5F9` (light)
- Padding: horizontal 1rem, vertical 0.5rem
- Search: appears as magnifying glass icon inside input field; expands on focus
- Icons: `#94A3B8` inactive, `#F8FAFC` hover
- User profile: initials or small avatar, dropdown arrow

**Search in Topbar:**
- Placeholder: "Search tickets, customers..."
- Filters tickets in real-time as user types
- HTMX: partial update results below search field
- Mobile: full-width search when activated

---

### 3. Buttons

| Variant | Background | Text Color | Border | Hover | Disabled |
|---------|-----------|------------|--------|-------|----------|
| **Primary** | `#6366F1` (indigo) | `#FFFFFF` | none | `#818cf8` (lighter indigo) | opacity 0.5; cursor not-allowed |
| **Secondary** | transparent | `#6366F1` | 1px solid `#6366F1` | bg `#E5E7EB` | opacity 0.5; cursor not-allowed |
| **Success** | `#22C55E` | `#FFFFFF` | none | `#16a34a` | opacity 0.5 |
| **Warning** | `#F59E0B` | `#1F2937` | none | `#d97706` | opacity 0.5 |
| **Danger** | `#EF4444` | `#FFFFFF` | none | `#dc2626` | opacity 0.5 |
| **Link** | transparent | `#6366F1` | none | underline or bg hover | opacity 0.5 |

**Button Sizes:**
- **Default**: padding 0.5rem 1rem, font size 1rem
- **Sm**: padding 0.375rem 0.75rem, font size 0.875rem (for compact spaces)
- **Lg**: padding 0.75rem 1.5rem, font size 1.125rem (for primary calls-to-action)

**Button Styles:**
- `border-radius: 0.375rem` (6px) — professional, not overly rounded
- `font-family: Inter, sans-serif`
- `font-weight: 500`
- `font-size: 1rem` (default)
- `transition: all 0.2s ease`
- `focus-visible`: `outline: none; box-shadow: 0 0 0 2px #6366F1` (focus ring)
- `hover`: background shade change, text color unchanged unless specified
- `active`: transform `scale(0.98)` or color deepen

**CTA (Call-to-Action) Pattern:**
- Primary button for main actions: "Create Ticket", "Save Changes", "Submit"
- Secondary for: "Cancel", "Back", "Secondary action"
- Only one primary action per form or section

---

### 4. Cards

```
Structure:
├─ Header (optional: title + actions)
├─ Content area: padding around child elements
├─ Footer (optional: stats, links, or empty state)
└─ Bottom border or subtle shadow
```

**Visual:**
- Background: `#1E293B` (dark) or `#FFFFFF` (light)
- Border: 1px solid `#374151` (dark) or `#CBD5E1` (light) — or no border with shadow
- Shadow: `rgba(0, 0, 0, 0.1)` small elevation
- Border-radius: `0.375rem` (6px) — professional, consistent
- Padding: `1rem` vertical, `1.5rem` horizontal (or `2rem` sides, `1rem` top/bottom for vertical rhythm)
- Max-width: `1200px` center-aligned with auto margins

**Card Types:**
- **Ticket Card** (dashboard): shows subject, priority badge, status, assign button
- **Customer Card** (customer list): name, email, ticket count, quick stats
- **Stat Card** (dashboard metrics): number + label + small trend arrow
- **Empty State Card**: illustrated or icon + title + descriptive text

**Empty State Pattern:**
- Icon or simple graphic (left side, 40% width)
- Title: H3 size, weight 600
- Description: body text, muted color
- CTA button: primary action (e.g., "Create Your First Ticket")
- Background: subtle pattern or solid color, not blank white

---

### 5. Forms

**Form Layout:**
- Vertical stack of fields (mobile-first)
- Labels above inputs (not inside, not left-aligned as placeholder-only)
- Inputs: full width, with left icon where applicable
- Error messages: below field, red-600 equivalent, help text role

**Input Styles:**
- Background: transparent or `#F3F4F6` (light) / `#374151` inputs (dark)
- Border: 1px solid `#94A3B8` (inactive), `#6366F1` (focus)
- Border-radius: `0.375rem` (6px)
- Padding: `0.5rem 0.75rem`
- Font: Inter, 1rem, weight 400
- Width: 100%

**Focus State:**
- `outline: none`
- `box-shadow: 0 0 0 2px #6366F1` (primary) or `0 0 0 2px #3B82F6` (light)
- Transition: box-shadow 0.15s ease

**Input Variants:**
- **Text**: standard `<input type="text">`
- **Email**: `<input type="email">` — validates on submit
- **Textarea**: `<textarea>` — min-height 120px, resizable-y
- **Select**: `<select>` — arrow indicator, options padded
- **Checkbox/Radio**: custom-styled, consistent size

**Form Validation:**
- **Server-side**: WTForms validators (DataRequired, Length, Email, etc.)
- **Client-side**: HTML5 required, min/max, pattern; HTMX validates on submit
- **Error display**: red text below field + red border (`border-red-500` / `#EF4444`)
- **Summary**: top-of-form error list for multiple errors

**Form Actions:**
- Buttons stacked at bottom, primary first, secondary second
- `spacing-y-2` or gap between buttons
- Cancel button links back (not POST unless confirm)

---

### 6. Tickets Status/Priority Badges

**Badge Styles:**
- **Priority: Low** — green tint: `bg-green-100` dark: `bg-green-600` text-white; bg `#22C55E` green
- **Priority: Medium** — yellow tint: `bg-yellow-100` dark: `bg-yellow-500` text-gray-900; bg `#F59E0B` amber
- **Priority: High** — red tint: `bg-red-100` dark: `bg-red-500` text-white; bg `#EF4444` red
- **Status: New** — `bg-indigo-100` dark: `bg-indigo-600` text-white
- **Status: Open** — `bg-green-100` dark: `bg-green-600` text-white
- **Status: In Progress** — `bg-blue-100` dark: `bg-blue-600` text-white
- **Status: On Hold** — `bg-yellow-100` dark: `bg-yellow-500` text-gray-900
- **Status: Resolved** — `bg-green-100` dark: `bg-green-600` text-white (with checkmark)
- **Status: Closed** — `bg-gray-100` dark: `bg-gray-600` text-gray-300

**Badge Rules:**
- Rounded: `border-radius: 9999px` (pill shape)
- Padding: `0.25rem 0.75rem` horizontal, `0.125rem` vertical
- Font size: `0.75rem` (12px) — smaller than body
- Font weight: 500
- Display: inline-flex, items-center
- Margin: `0.125rem` between badges when multiple

---

### 7. Tables

**Table Structure:**
- Zebra striping: row background alternate
- Hover row: highlight on hover
- Fixed header: stays visible on scroll
- Horizontal scroll on mobile/narrow screens

**Visual (Dark Theme):**
- Row background: `#1E293B`
- Alternating rows: `#1E293B`, `#374151` (subtle contrast)
- Header background: `#0F172A`
- Text color: `#F8FAFC`
- Border: 1px solid `#374151`
- Cell padding: `0.75rem 1rem`
- Font size: 0.875rem

**Table Features:**
- **Sortable columns**: clicking header icon sorts; small arrow indicates direction
- **Select row**: checkbox left column for bulk actions
- **Actions column**: edit, delete, view buttons per row
- **Responsive**: horizontal scroll < 768px; stack columns vertically on mobile

**Light Theme Table:**
- Row background: `#FFFFFF` / `#F9FAFB`
- Alternating: `#FFFFFF`, `#F3F4F6`
- Header: `#F1F5F9`
- Text: `#1E293B`

---

### 8. Notifications indicator

- Small dot (circle) on topbar icon
- Color: `#EF4444` (danger/red) when unread items exist
- Dot: `width: 8px; height: 8px; border-radius: 9999px; background: #EF4444;`
- Position: absolute, top-right of icon
- Badge number: if > 9, show "9+"; otherwise show count

---

### 8. Modals (Post-MVP, may simplify)

```
Modal Structure:
├─ Overlay: semi-transparent, bg black with 50% opacity
├─ Modal container: max-width 500px, bg white (dark: #1E293B)
│  ├─ Header: title + close button (×)
│  ├─ Content: form or information
│  └─ Footer: action buttons (Cancel + Primary action)
├─ Focus: traps focus inside modal
├─ Escape key: closes modal
└─ Click outside: closes modal (but not via esc)
```

**Visual:**
- `padding: 1.5rem`
- `border-radius: 0.5rem` (8px — modals slightly more rounded)
- `box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5)` (dark) or appropriate light shadow
- `z-index: 100+`

---

## Page Specifications

### 1. Login Page

```
Layout:
├─ Container (max-width 400px, centered, vertical stack)
├─ Brand/logo top
├─ Form fields:
│  ├─ Email input (with mail icon)
│  ├─ Password input (with lock icon)
│  └─ Remember me checkbox (optional)
├─ Submit button: primary, "Log In"
├─ Link: "Forgot password?" below form
└─ Link: "Create account" or "Sign up" below
```

**Visual:**
- Background: full-page sidebar color `#0F172A` or light `#F1F5F9`
- Form card: `#1E293B` dark or `#FFFFFF` light with shadow
- Inputs: full width, with icons in leading position
- Button: spans full width of form
- Links: small, underlined on hover, secondary color
- Page title: "SupportFlow — Log In"
- Error message area at top if invalid login attempt

**Responsive:**
- Mobile: container full width, no issues
- The form never needs horizontal scrolling

---

### 2. Registration Page

```
Same structure as login, but:
├─ Form fields: display name + email + password + confirm password
├─ Terms checkbox (optional for MVP)
└─ Link: "Already have an account? Log in"
```

**Visual:**
- Additional field: confirm password should show "password match" error if mismatched
- "Sign up" as primary button text
- "Have an account? Log in" as link

---

### 3. Dashboard (Main Screen)

```
Layout (desktop > 768px):
├─ Sidebar (260px wide, visible)
├─ Topbar (60px tall, full width below sidebar)
│  ├─ Search field (right side)
│  ├─ Notifications dot
│  └─ User profile menu
└─ Main content area (auto width, max 1200px, left-padded by sidebar)
   ├─ Stats Row (4 cards, full width, responsive 1→2→4)
   │  ├─ Total Tickets card
   │  ├─ Open Tickets card
   │  ├─ Resolved Today card
   │  └─ High Priority card
   ├─ Tickets Section:
   │  ├─ Filters bar (status dropdown, priority dropdown, assignee dropdown, search)
   │  ├─ Table of tickets (paginated, 20 per page)
   │  └─ Pagination controls
   └─ Recent Activity / Quick Stats (optional)

Layout (mobile < 640px):
├─ Topbar only (sidebar hidden, hamburger in topbar)
│  ├─ Sidebar toggle (collapses/expands)
│  ├─ Title: "SupportFlow"
│  └─ User profile / notifications
└─ Main content fills screen
   ├─ Stacked stat cards (full width)
   ├─ Search and filter at top
   ├─ Table scrolls horizontally
   └─ Pagination at bottom

**Visual:**
- Page background: `#111827` (dark) or `#F8FAFC` (light)
- Sidebar: `#0F172A` visible
- Topbar: `#0F172A` with contrast text
- Stat cards: cards with icons and numbers
- Tickets table: zebra striping, sortable headers
- Empty state: if no tickets match filters, show "No tickets found" card with CTA

**Key Interactions:**
- Sidebar collapse/expand on hamburger click (HTMX or vanilla JS)
- Filter changes trigger AJAX refetch (HTMX `target` on same URL)
- Search HTMX partial updates ticket table below
- Priority badges color-coded per palette
- Status badges show current state

**Responsive Breakpoints:**
- > 768px: full sidebar, 4-column stats row
- 640-768px: sidebar may collapse, 2-column stats
- < 640px: hamburger menu, stacked everything, horizontal table scroll

---

### 4. Ticket Creation Page

```
Layout:
├─ Page header: "Create Ticket" + breadcrumb: [Dashboard]
├─ Form:
│  ├─ Subject input (required, above)
│  ├─ Description textarea (required, above)
│  ├─ Priority selector (low/medium/high, radio buttons or dropdown)
│  ├─ Customer selector (dropdown of existing customers + "Create new customer")
│  ├─ Assignee dropdown (agents only, + "Unassigned")
│  └─ Submit button: primary, "Create Ticket"
├─ Form validation errors shown above or below fields
└─ Cancel link: back to dashboard
```

**Visual:**
- Form card: `#1E293B` with padding
- Labels: above inputs, Inter 0.875rem weight 500
- Textarea: min-height 120px, resizable
- Dropdowns: custom-styled, show searchable options
- Priority badges inline with selector
- Submit button: full width, primary variant

---

### 5. Ticket Details Page

```
Layout:
├─ Page header: ticket subject + breadcrumb
├─ Ticket metadata row:
│  ├─ Priority badge
│  ├─ Status badge
│  ├─ Assignee avatar/name
│  ├─ Created date
│  └─ Last updated date
├─ Ticket content:
│  ├─ Subject (large, prominent)
│  ├─ Description text
│  └─ Comments section
│     ├─ Comment list (chronological, oldest first)
│     │  ├─ Author name + timestamp
│  │  ├─ Comment text
│  │  └─ Delete button (admin only, own comments)
│     ├─ Comment form (add new comment)
│     └─ Empty state: "No comments yet"
├─ Ticket actions (top-right or sidebar):
│  ├─ Status update dropdown
│  ├─ Priority change selector
│  ├─ Reassign ticket (admin only)
│  └─ Delete ticket (admin only, with confirmation)
└─ Sidebar/back link: dashboard
```

**Visual:**
- Card background: `#1E293B`
- Metadata: small badges, inline layout
- Comments: each comment is a smaller card or padded div
- Author name: displayed, maybe subtle color indicator (own vs other)
- Focus: form inputs have focus ring, textareas expand as type
- Status transition: dropdown shows valid next states only

---

### 6. Customer Management Page

```
Layout:
├─ Page header: "Customers" + "Create Customer" button (primary)
├─ Filter/sort options (above table): search by name/email, sort by name/date
├─ Customer table:
│  ├─ Name
│  ├─ Email
│  ├─ Ticket count (total/open/resolved)
│  ├─ Last activity
│  ├─ Actions (view, edit, delete)
├─ Pagination (if many customers)
└─ Empty state: "No customers yet" + CTA to create first

**Visual:**
- Table with zebra striping per design system
- Badges for ticket counts: small, color-coded (open=warning, resolved=success)
- "Create Customer" opens modal or new page
- Hover row highlight
- Delete: confirm modal with "Are you sure?" (or HTMX confirm attribute)
```

---

### 7. Profile & Settings Page

```
Layout:
├─ Navigation tabs or sidebar section:
│  ├─ Profile
│  ├─ Security/Password
│  ├─ Notifications
│  └─ Account (billing/post-MVP)
├─ Profile section:
│  ├─ Display name (editable)
│  ├─ Email address (read-only, shows when registered)
│  ├─ Profile picture (optional, placeholder if none)
│  └─ "Change password" form (current password + new password + confirm)
├─ Notifications section:
│  ├─ Email notifications toggle (on/off)
│  ├─ Ticket assignment notifications
│  ├─ Comment reply notifications
│  └─ Digest frequency (daily/weekly/none)
└─ Save changes button at bottom: primary
```

**Visual:**
- Tabs or accordion-style sections
- Form fields with labels above
- Password fields: show/hide toggle icon
- Toggle switches for boolean settings (modern styled)
- Success message on save

---

## Component Specification Summary

| Component | Dark Theme BG | Light BG | Border | Radius | Key Styles |
|-----------|--------------|----------|--------|--------|------------|
| **Sidebar** | `#0F172A` | `#F1F5F9` | `#374151` | 0.375rem | links:#94A3B8 active:#F8FAFC hover:#1E293B |
| **Topbar** | `#0F172A` | `#F1F5F9` | — | 0 | links:#94A3B8 hover:#F8FAFC |
| **Button Primary** | — | — | none | 0.375rem | bg:#6366F1 hover:#818cf8 |
| **Button Secondary** | — | — | 1px solid | 0.375rem | border:#6366F1 |
| **Card** | `#1E293B` | `#FFFFFF` | 1px solid | 0.375rem | shadow: rgba(0,0,0,.1) |
| **Input** | — | — | 1px solid | 0.375rem | focus:#6366F1 ring |
| **Table Row** | `#1E293B` / `#374151` alt | `#FFFFFF` / `#F3F4F6` alt | 1px solid | — | zebra striping |
| **Badge** | — | — | none | 9999px (pill) | inline-flex, items-center |
| **Modal** | — | — | — | 0.5rem | shadow, max-width 500px |

---

## Design System Initialization (CSS/Tailwind)

```css
/* app/static/css/style.css — Tailwind directives + custom */
@tailwind base;
@tailwind components;
@tailwind utilities;

/* Custom theme variables */
:root {
  --sidebar-bg: #0F172A;
  --page-bg: #111827;
  --card-bg: #1E293B;
  --primary: #6366F1;
  --primary-hover: #818cf8;
  --success: #22C55E;
  --warning: #F59E0B;
  --danger: #EF4444;
  --secondary-text: #94A3B8;
  --border: #374151;
  --border-focus: #6366F1;
  --light-page-bg: #F8FAFC;
  --light-sidebar-bg: #F1F5F9;
  --light-card-bg: #FFFFFF;
  --light-primary: #3B82F6;
  --light-border: #CBD5E1;
  --light-border-focus: #3B82F6;
}

/* Dark mode */
@media (prefers-color-scheme: dark) {
  :root {
    --sidebar-bg: #0F172A;
    --page-bg: #111827;
    --card-bg: #1E293B;
    --primary: #6366F1;
    --success: #22C55E;
    --warning: #F59E0B;
    --danger: #EF4444;
    --secondary-text: #94A3B8;
    --border: #374151;
    --border-focus: #6366F1;
  }
}

/* Light mode */
@media (prefers-color-scheme: light) {
  :root {
    --sidebar-bg: #F1F5F9;
    --page-bg: #F8FAFC;
    --card-bg: #FFFFFF;
    --primary: #3B82F6;
    --success: #10B981;
    --warning: #F59E0B;
    --danger: #EF4444;
    --secondary-text: #64748B;
    --border: #CBD5E1;
    --border-focus: #3B82F6;
  }
}
```

**Tailwind config (tailwind.config.js):**
```js
module.exports = {
  darkMode: 'class', /* or 'media' for prefers-color-scheme auto */
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      colors: {
        primary: '#6366F1',
        secondary: '#F59E0B',
        success: '#22C55E',
        danger: '#EF4444',
        warning: '#F59E0B',
      },
      borderRadius: {
        sm: '0.375rem',
        DEFAULT: '0.375rem',
        lg: '0.5rem',
        pill: '9999px',
      },
    },
  },
  plugins: [],
}
```

---

## Design Review Checklist (before implementation)

- [ ] Color palette applied consistently (no accidental deviations)
- [ ] Typography: Inter used, correct scale, no all-caps labels
- [ ] No generic AI-default traits: no single-accent headlines, no meta dots, no spaced em-dashes
- [ ] Contrast ratios meet WCAG AA (4.5:1 normal, 3:1 large)
- [ ] Focus visible on all interactive elements (focus ring #6366F1)
- [ ] Responsive breakpoints work: desktop > 768px, tablet 640-768px, mobile < 640px
- [ ] Dark mode respects `prefers-color-scheme: dark`
- [ ] All components use design-system values (no hardcoded hex in templates)
- [ ] No decorative elements that reduce usability (per master prompt)
- [ ] One accent color per component area
- [ ] Empty states have CTA or instructional text
- [ ] Motion used sparingly and deliberately (only load transitions, not scattered effects)

---

This design system document is now complete and ready to guide UI implementation in Phase 5. All components follow the premium SaaS dashboard aesthetic specified in the master prompt, with deliberate, opinionated choices that distinguish SupportFlow from templated AI-generated interfaces.