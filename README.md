<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg" />
  <img src="assets/header-light.svg" width="100%" alt="Sultonzoda Abdulloh — Software Engineer. Web, mobile, backend and AI. Available for new projects." />
</picture>

### Hi, I'm Abdulloh — I build complete software products.

Web apps, mobile apps for Android and iOS, and the APIs and databases behind them: from the first sketch to production and support after release. Right now I'm building the **NIZOM CRM** mobile app in Flutter.

**[Telegram](https://t.me/sultonzoda_abdulloh)** &nbsp;·&nbsp; **[Email](mailto:sultonzoda2011@gmail.com)** &nbsp;·&nbsp; **[Instagram](https://www.instagram.com/sultonzoda_dev)** &nbsp;·&nbsp; Tajikistan,&nbsp;UTC+5 &nbsp;·&nbsp; Tajik,&nbsp;Russian,&nbsp;English

## What I do

- **Web applications** — admin panels, dashboards and customer-facing apps in React, Next.js and TypeScript.
- **Mobile applications** — Flutter apps for Android and iOS; web products shipped as apps with Capacitor.
- **Backend and APIs** — NestJS on PostgreSQL with Prisma: authentication, roles and permissions, clean data models.
- **Real-time and integrations** — WebSocket features, Telegram bots, push notifications, third-party APIs.
- **AI features** — LLM-powered features on the Gemini API: generated content, assessments, structured output.
- **Delivery** — CI/CD on GitHub Actions, Docker, automated checks and error monitoring with Sentry.

## Selected work

### NIZOM CRM &nbsp;<sub>web + mobile · team product</sub>

CRM for education centers, courses and private schools in Tajikistan. It runs the daily work of a center: students and groups, attendance journal, schedules, tuition payments and debts, reports.

- **Mobile app for Android and iOS** in Flutter: six roles from student to super admin, each with its own home screen.
- **Ready for real conditions:** offline cache with Drift, push notifications through Firebase, crash reporting with Sentry.
- **Three languages** — Russian, English and Tajik — with CI checks that every key exists in all of them.
- **Quality gate on every change:** static analysis, formatting, design-rule and localization checks, tests.

`Flutter` `Dart` `Riverpod` `go_router` `Dio` `Drift` `Firebase` `Sentry`

[nizom.tj](https://nizom.tj) &nbsp;·&nbsp; source code is private

### TradeCRM &nbsp;<sub>full-stack</sub>

CRM for markets and shops: sales, customer debts, products, transactions and analytics in one system.

- Role-based access, partial payments and refunds, debt tracking and analytics dashboards.
- Android app built from the same codebase with Capacitor.
- REST API with JWT auth, Swagger docs, rate limiting and security headers.

`React Router` `TypeScript` `TanStack Query` `NestJS` `Prisma` `PostgreSQL` `Capacitor`

[Live app](https://crm-trade.vercel.app) &nbsp;·&nbsp; source code is private

### SkillCheck &nbsp;<sub>AI · team project</sub>

AI-powered skill assessment for developers: the Gemini API generates a new set of questions for every run.

- Marathon mode with rising difficulty and a quick 10-question test.
- Global leaderboard, personal rank and result history; multilingual interface.

`Next.js` `React` `TypeScript` `Gemini API` `Redux Toolkit` `TanStack Query` `Zod`

[Live demo](https://skillcheck.kavsaracademy.tj/) &nbsp;·&nbsp; [Source](https://github.com/makhsumovM/savol-bot)

### ClassView &nbsp;<sub>full-stack</sub>

Platform for education centers: parents watch a live stream from their child's classroom camera, while center admins manage centers, classrooms and parents.

- Live HLS video in the browser; roles are checked against the database on every request.
- Email one-time codes for password reset; interface and validation messages in English, Russian and Tajik.

`React` `TypeScript` `RTK Query` `hls.js` `NestJS` `Prisma` `PostgreSQL` `Docker`

[Frontend](https://github.com/sultonzoda2011/classview) &nbsp;·&nbsp; [Backend](https://github.com/sultonzoda2011/classview-backend)

**Also:** [Pixel Runner](https://sultonzoda2011.github.io/pixel-runner/) — a browser endless runner with game modes, weather effects and local saves ([source](https://github.com/sultonzoda2011/pixel-runner)).

## Toolbox

**Web**<br />
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=ts,js,react,nextjs,vite,tailwind,redux&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=ts,js,react,nextjs,vite,tailwind,redux&theme=light" />
  <img src="https://skillicons.dev/icons?i=ts,js,react,nextjs,vite,tailwind,redux&theme=light" alt="TypeScript, JavaScript, React, Next.js, Vite, Tailwind CSS, Redux" />
</picture>

**Mobile**<br />
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=dart,flutter,firebase,androidstudio,apple&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=dart,flutter,firebase,androidstudio,apple&theme=light" />
  <img src="https://skillicons.dev/icons?i=dart,flutter,firebase,androidstudio,apple&theme=light" alt="Dart, Flutter, Firebase, Android, iOS" />
</picture>

**Backend**<br />
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=nodejs,nestjs,prisma,postgres&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=nodejs,nestjs,prisma,postgres&theme=light" />
  <img src="https://skillicons.dev/icons?i=nodejs,nestjs,prisma,postgres&theme=light" alt="Node.js, NestJS, Prisma, PostgreSQL" />
</picture>

**Delivery**<br />
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=git,githubactions,docker,sentry&theme=dark" />
  <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=git,githubactions,docker,sentry&theme=light" />
  <img src="https://skillicons.dev/icons?i=git,githubactions,docker,sentry&theme=light" alt="Git, GitHub Actions, Docker, Sentry" />
</picture>

**Also:** TanStack Query · React Hook Form · Zod · shadcn/ui · Zustand · Riverpod · Capacitor · REST · WebSocket · JWT · Telegram Bot API · Gemini API · Playwright

## How I work

- **Product first.** I start from the users and the business goal, then pick the stack that fits.
- **Type-safe end to end.** TypeScript and Dart, with data validated at the boundaries.
- **Automated, not manual.** Tests, static analysis and formatting run in CI on every change.
- **Built for real conditions.** Loading, empty, error and offline states, error monitoring and localization from the start.
- **Secure by default.** Role-based access, JWT authentication and credentials kept in secure storage.

`Discover` → `Plan` → `Build in small, reviewable steps` → `Launch and support`

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=sultonzoda2011&background=0D1117&border=30363D&stroke=30363D&ring=38BDF8&fire=38BDF8&currStreakNum=F0F6FC&sideNums=F0F6FC&currStreakLabel=38BDF8&sideLabels=7D8590&dates=7D8590&border_radius=12" />
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com/?user=sultonzoda2011&background=FFFFFF&border=D0D7DE&stroke=D0D7DE&ring=0284C7&fire=0284C7&currStreakNum=1F2328&sideNums=1F2328&currStreakLabel=0284C7&sideLabels=59636E&dates=59636E&border_radius=12" />
  <img src="https://streak-stats.demolab.com/?user=sultonzoda2011&background=FFFFFF&border=D0D7DE&stroke=D0D7DE&ring=0284C7&fire=0284C7&currStreakNum=1F2328&sideNums=1F2328&currStreakLabel=0284C7&sideLabels=59636E&dates=59636E&border_radius=12" alt="GitHub contributions and streak" />
</picture>

## Let's work together

Have a product to build or improve? Send a short message with the goal, the deadline and the budget — that is enough to start.

**[Telegram](https://t.me/sultonzoda_abdulloh)** &nbsp;·&nbsp; **[Email](mailto:sultonzoda2011@gmail.com)** &nbsp;·&nbsp; **[Instagram](https://www.instagram.com/sultonzoda_dev)**
