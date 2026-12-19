# prodesk — Prodesk.tech Marketplace (Next.js)

![Next.js](https://img.shields.io/badge/Next.js-14-black?style=flat-square&logo=next.js&logoColor=white)
![React](https://img.shields.io/badge/React-18-61DAFB?style=flat-square&logo=react)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?style=flat-square&logo=typescript&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-3-06B6D4?style=flat-square&logo=tailwindcss)

> **Prodesk.tech — Software & Gaming Solutions Marketplace**: the plan behind this repo is a digital marketplace for authentic software, games and digital products. Today the code holds the Next.js scaffold plus a playful interactive page — the active marketplace front end lives at **[prodesk-frontend](https://github.com/red1-for-hek/prodesk-frontend)**.

## What's inside right now

Two things share this repository:

1. **The Next.js 14 App Router scaffold** for the Prodesk.tech marketplace (`src/app/` with layout + page, TypeScript, Tailwind).
2. **The "Porte Bos" survey page** — the current homepage. A dark, glassy intro asks *"Enter The Web?"*; after entering, a video plays and the page asks **"Tor syllabus sesh hoise?"** (*"Is your syllabus finished?"* in Bengali). The **Yes** button runs away from your cursor, and pressing **No** stops the video and pops the verdict. A small interactive experiment in state, refs and pointer-chasing buttons.

## Tech stack

| Layer | Tech |
| --- | --- |
| Framework | Next.js 14 (App Router) |
| UI | React 18 + TypeScript |
| Styling | Tailwind CSS |
| Animation | Framer Motion |
| State | Zustand |
| UI primitives | Headless UI, Radix slot, lucide-react |
| Carousel / toasts | Embla Carousel, react-hot-toast |

## Getting started

```bash
git clone https://github.com/red1-for-hek/prodesk.git
cd prodesk
npm install

npm run dev      # development server
npm run build    # production build
npm run start    # run the production build
npm run lint     # eslint
```

## Roadmap

- [ ] Rebuild the marketplace UI on this Next.js base (product grid, search, cart)
- [ ] Product detail pages + checkout flow
- [ ] Admin panel integration
- [ ] Move the "Porte Bos" page to its own route (`/porte-bos`)

## Status

Early experiment — the marketplace ambition stays, the code is a scaffold plus a survey page for now. The live marketplace front end (React + Vite, with admin panel docs) is in [prodesk-frontend](https://github.com/red1-for-hek/prodesk-frontend).

---

Built by [Redoyanul Haque](https://github.com/red1-for-hek) — developer from Bangladesh.

**Suggested Topics:** `nextjs` `ecommerce` `marketplace` `react` `typescript` `tailwindcss` `framer-motion` `zustand` `bangladesh`
