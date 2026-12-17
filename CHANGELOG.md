# Changelog

Tracks changes to `marin-app-template` itself — repository structure, starter shell, scaffolding, and documentation. This is separate from `platform.shell` in `marin.yml`, which pins the vendored Marin App Shell runtime.

Existing applications do not automatically inherit these changes. Template changes only affect projects created after the change; see `TEMPLATE_VERSION` and the README's "Project manifest and versions" section.

## Unreleased

- The app can be added to a phone's, tablet's or computer's home screen, and its pages open offline after one visit with a connection.
- MarinOS search finds courses, notes, slides, quizzes and key terms. `scripts/publish.py` writes the list, `search-index.json`.
- Update the vendored Marin App Shell to 2.20.0. Every phone, email, file and outside link now shows an icon and words that say what it does, and outside links open in the same tab. `scripts/check.sh` runs `audit-links.py`.
- The specs, schema notes and PowerPoint docs no longer mention an editor or authoring tool. Learn has none: content is written as files and published with the scripts. Editor-only rules (toolbars, repair offers, duplication, paste handling) are gone, and the rest now name the Producer, Consumer or validator. Markdown section 31 is now "Unsupported content." Removed the `legacy-deck` test fixture, which nothing used.

- The page no longer jumps while the catalog loads (App Shell 2.12.0 and `data-loading` on `#start`).

- Remove the authoring editor. The `editor/` app, its dialogs, rich-text editing, reordering and browser PowerPoint screen, `docs/editor/`, `js/storage.js` (the editor's IndexedDB workspace), `vendor/marin-sortable/`, and every test that opened the editor are gone, along with the unused authoring functions in `js/core/model.js` (827 lines down to 309), the DOM renderer in `js/core/markdown.js`, `setSlideContentSequence`, and the `editorStateVersion` field. The viewer, the publish scripts, the validator and the command-line PowerPoint exporter (`scripts/generate_pptx.mjs`) are unchanged, and so are the package and Markdown format specs, which still describe what any authoring tool must do. `check.sh` runs the standard button audit without an editor exemption. Git keeps everything removed.

- A list now ends where CommonMark says it does. Everything after a list (a table, a code block, a heading, a quotation, a paragraph) used to be taken into the list's last item, so pasting a list followed by a table, or opening a document with a list in the middle, lost the structure after the list. After a blank line, a line that is not indented under the item ends the list, and a heading, quotation, code fence or table at the list's own margin ends it with no blank line. Indented paragraphs, nested lists, code and tables still belong to their item. Every string in the four courses and four quizzes parses exactly as before.
- Security scan fixes in the rich editor. The editor no longer inserts any HTML text. It builds the nodes it shows straight from the parsed Markdown (`renderMarkdownDom` in `js/core/markdown.js`, next to `renderMarkdown`): each element is made from a name written in that file, each piece of text is set as text, and the few attributes are set from checked values (a link must be `#`, `http`, `https`, `mailto`, `tel` or `marin-ref`; an image must be a `data:image` or `blob:` source). Pasted HTML is only read to make Markdown; no pasted markup reaches the page. The Text style menu can only make its own styles (it could make any element). A table cell with inline code that holds a backslash and a pipe no longer splits its row. A new browser test (`tests/browser_editor_paste_security.py`) checks the new renderer against `renderMarkdown` on every construct, hostile Markdown and sources, hostile and ordinary pastes, the style menu and table cells.
- Remove the `archive/` folder of old course packages (six zips). Git keeps them. The one test that used an old package now builds its quiz with one question too many from a published course.
- Copy results on a quiz result now offers Text, HTML and Markdown. The app uses the shell that keeps line breaks in Markdown.
- The button that copies a note's address is now "Copy link" with the link icon, not "Share" with the share icon.
- On a note, Copy is one icon button with a menu of Text, HTML and Markdown, and Copy link, Copy and Print appear once, above the note. The course's theme badges sit in a Themes box below Sources. On a quiz result, "Share results" is now "Copy results" with a menu of Text and Markdown.

- Say "Slides" instead of "Deck" or "Slide deck" everywhere learners and authors see it: the course cards, page headings, breadcrumbs, the editor, PowerPoint messages, and the Data 101 and Schema 101 packages. Code names such as `deck` and the `slides` page address are unchanged.
- Remove the PDF code. Publishing no longer builds a PDF for each course, and `scripts/generate_pdf.py` and its old spec are gone. The Download PDF button was already hidden. Browser printing still works.
- Update to the app shell with the "On this page" helper. Marin Learn drops its own scroll-tracking code and uses the shell's. Declare in `marin.yml` that Marin Learn uses no AI and no outside services, so the Tech page no longer says "Not documented".
- Fix the live site showing only "Loading Marin Learn…". The `publish.yml` workflow uploaded just the generated catalog as the whole Pages site, so whenever it finished after the normal Pages build the app's scripts and styles disappeared (404). It no longer deploys. It now checks that `learning/` and `catalog.json` match `packages/` (`scripts/check_published.py`), and a test keeps deploy steps out of it.
- Add `scripts/validate_package.mjs`: checks a package against every rule, including the Note, deck, and quiz rules, and prints each error and warning.
- Add the Schema 101 Note (twelve sections, from Schema.org, the Wikipedia Database schema page, and one JSON Schema example) and rename the Schemas course to Schema 101. A copy of the earlier package is in `archive/`. Examples now need at least 1 entry instead of 3.
- Decks for Data 101 (16 slides) and Schema 101 (19 slides; the checklist, user stories, and questions are one slide each, and key terms use three) are now built from their Notes by `scripts/build_note_deck.mjs`, at 45 words per slide, with section-name titles and no speaker notes. Slides can show one code sample with `marin:codeRange`. The sample JSON Schema in Schema 101 is trimmed to 13 lines to fit a slide. Old slides are gone from both packages; the earlier packages are in `archive/`. Course pages show theme badges below the Notes, Deck, and Quiz cards instead of in the header, and Notes pages show them at the bottom of the page, below the closing Share, Copy note, and Print buttons.
- Deck viewer: slide text scales with the slide (larger), a Note section alone on a slide no longer repeats its title as a blue heading (in the viewer and in the PowerPoint export), and the title slide has no gradient, is centered, shows the course icon above the title, and shows the Note's description below it.
- Quizzes have at most 10 questions (JSON Schema `maxItems`, validator, and publish script). The Data 101 and Schema 101 quizzes are rebuilt from their Notes: 10 questions each (8 single-choice and 2 true or false, no select-all questions), asked about the topic rather than "the notes", tied to Note sections, built by `scripts/build_note_quiz.mjs` from `source/quizzes/`. The earlier reading material, content blocks, objectives, Markdown files, and old question banks are removed from both packages (copies are in `archive/`). Share on a failed result reads "I did not pass the Data 101 quiz.", the page heading with I for You. The quiz results page links each question's source to its section of the notes and lists Sections to review. Quizzes are named "<title> — quiz".
- MarinOS 101 is removed from Marin Learn: its course, catalog entry, and `hidden.json` are gone. Its package stays only as the editor's reference test fixture, `tests/fixtures/reference-package/marinos-foundations.zip`.
- Decks are named "<title> — deck". The deck page's name and slide count are left aligned, and every slide but the title slide has a footer with the course icon and title.
- Examples can have a Code subsection (`marin:code`, up to 3 samples of 1,500 characters): shown under the links with a Copy code button, included in Copy note, and shown on slides. Schema 101 now has two County-setting JSON Schema samples, a service request schema and a sample request that follows it.
- Add `hidden.json`: courses listed there are published but left out of the catalog and theme pages, and direct links still work. MarinOS 101 is hidden.
- Add the Notes content type (schema and validation only, no viewer or editor yet): `marin:Note` and `marin:NoteSection`, character limits and item counts in the JSON Schema, section order and required sections in the validator and the publish script, writing advice (reading level, sentence case), `marin:itemRange` for slides that show part of a section, and Note sections as quiz and deck sources. Decks and quizzes can now be based on a Note.
- The Help cards are secondary cards (`app-card--secondary`: smaller icon, title, and description), and their descriptions are now 15 words or fewer, like the other cards.
- "On this page" bolds the link for the section being read as you scroll, on Notes and on the older reading pages.
- The Note page heading reads "<title> notes" (for example "Data 101 notes").
- Note sections are boxes (card look without the shadow), and the Learn more section is now called Sources.
- Add Problem and Solution sections to Notes (plain text, 300 characters each, after Why it matters) and a Section standards table in `docs/notes/SPEC.md`. The Note page shows the course's theme badges in place of the Note badge.
- Add the Data 101 Note (eleven sections, no Examples yet) from the U.S. Federal Data Strategy principles and four UK government frameworks. The course's Notes card now opens it. The old reading material stays in the package for the deck and quiz, and a copy of the earlier package is in `archive/`.
- Add the Note viewer: twelve sections on the Notes layout with "On this page", Share, Copy note (top and bottom), Print with icons above and below the note, a checklist that keeps nothing, and Deck and Quiz cards below. Cards with no description get one from the resource name, such as "Take the Plain language 101 quiz." A Note section shown on a slide, in the PowerPoint export, or as a quiz source works through generated Markdown. A course with a Note shows it as its Notes card. Fix a quiz crash when a quiz has no grade scale.
- Fix `scripts/publish.py` type matching so `assessments` counts quizzes, not questions, and add `notes` to `resourceCounts` in `catalog.json`.
- Add `docs/notes/SPEC.md`, a sample Note package (`examples/example-note.js`), and tests.
- Clean up the Marin Learn catalog and course pages: `shapes` app icon, a Search heading and a Courses heading, MarinOS-style cards whose title is the link, no resource badges, and breadcrumbs (`Catalog / Course`) in place of back buttons.
- Course pages show **Notes**, **Deck**, and **Quiz** cards with icons. Every viewer page ends with a Help section (Coaching, Training, Workshops; placeholder links for now).
- Hide course levels for now (filter and badges). Rename the home list to Catalog, move the breadcrumb above the content on Notes, Deck, and Quiz pages, show "On this page" in a right-hand column on Notes, and add a Sources section from a material's `citation` or `isBasedOn` lists. Help cards have icons. Notes pages hide Download PDF for now, add a Share button that copies the link, and show Deck and Quiz cards below the notes. Notes are titled `<Course> notes` and their descriptions are general.
- Add theme pages (`?theme=data`) that list a theme's courses. Theme badges on course cards and course pages link to them, and the homepage has a Themes section with a badge for every theme.
- Refresh the quiz results card: `square-sparkles` icon and quiz name above the result, grade and percent as `A / 100%`, "You passed!" in a clear green (also used for Correct badges and correct choices) and "You did not pass" in red, no points line, no separate title box, and a Share button that copies the result with a link to the course page.
- Add seven themes in `themes.json`. A course names its themes in its `about` list; `scripts/publish.py` checks them and writes them to `catalog.json`. The catalog has a Theme filter and shows themes on each card.
- Retitle courses in sentence case, drop "County Leader's", rename MarinOS Foundations to MarinOS 101, and shorten card descriptions to 15 words or fewer.
- Fix project-status false positives for valid URL-valued licenses on learning resources and assets, and show a clear “No issues found” success state when validation is clean.
- Replace all browser-native JavaScript prompt, confirmation, and alert interactions in Marin Learn Authoring with one shared native HTML `<dialog>` and normal form component.
- Add inline required-field validation, safe destructive confirmations, deterministic keyboard/focus behavior, responsive light/dark styling, a native-dialog regression guard, browser coverage, and editor dialog documentation.
- Preserve existing model, persistence, package, Markdown, asset, quiz, slide, and export operations while converting affected UI control flow to asynchronous form results.

## 2.0.2

- Update `marin.yml`'s starter `project.status` from `prototype` to `alpha`, matching MarinOS's new app status enum (`alpha`/`beta`/`live`) — see `marin-os`'s `#status` page. `prototype` is no longer a recognized value.

## 2.0.1

- Update the vendored Marin App Shell from 1.0.1 to 1.1.1 and pin `platform.shell: 1.1.1`.
- Synchronize the shell-managed local font and Lucide icon assets using the App Shell installer while preserving template-owned assets and application scaffolding.
- Adopt the App Shell 1.1.1 installer behavior that updates an existing `marin.yml` `platform.shell` value as part of the validated, rollback-protected installation.
- Update starter and developer documentation to reflect the current shell installation and upgrade workflow.
- Keep the existing Marin App Shell component structure, starter placeholders, CSP/referrer-policy metadata, security tooling, and application-specific CSS/JavaScript unchanged.
- This is a maintenance update to the template. Existing applications continue to upgrade their pinned Marin App Shell independently.

## 2.0.0

- Replace copied banner, header, navigation, information sections, footer, and Feedback markup with the five Marin App Shell web components. Preserve the `APP_*` starter placeholders and app-owned About/Accessibility content.
- Vendor the unmodified Marin App Shell 1.0.1 distribution and pin `platform.shell: 1.0.1`. The shell includes the Pico/shared UI baseline and the header identity link to `./`.
- Remove the legacy `shared/` runtime, standalone Pico stylesheet, `BRAND_VERSION`, and unused starter icon files. Keep existing font assets and security reporting/review metadata unchanged.
- Load the shell before the app with deferred scripts. Keep `#start` as the default workflow, add a JavaScript-disabled message, and let the shell create standard navigation and status infrastructure.
- Rewrite starter/developer/agent guidance for component-owned markup and versioned shell upgrades. Add license notices and structural, integrity, and optional browser checks.
- Emit static CSP and referrer-policy meta tags from `security.json` before resource loading. Add explicit shell feed and data-image allowances, keep script/style/font sources local, and retain the documented header-only gaps.
- Add an idempotent security-meta emitter, read-only consistency checks, offline regression tests, and browser CSP enforcement probes.
- This is a breaking starter-layout change, not a required version migration for already deployed apps. Existing apps upgrade their pinned shell independently.

## 1.2.1

- Expand the standard footer into local-app navigation: plain-text app name plus **About**, **Security**, **Accessibility**, and **Updates**, with **MarinOS** on its own line.
- Keep the informational destinations as hash-routed sections within `index.html`; add the standard `#accessibility` section alongside the existing About, Updates, and Security sections.
- Keep **About** and **Updates** in the application header navigation and remove the default **Start** header item.
- Add responsive footer styles in `shared/app-brand.css`.

## 1.2.0

- Add security setup so new apps start compliant with the MarinOS security standard: a starter `security.json` (the `internal` profile, with `APP_OWNER` placeholders), `SECURITY.md`, a generated `.well-known/security.txt`, a `#security` section wired to the shared renderer in `marin-ui` 1.18.0, an About → Security link, and a README "Security" section. Nothing here needs `APP_NAME`-style identity fields — `marin.yml` already owns identity.
- Add an empty `.nojekyll` file. Apps deployed from a branch (GitHub Pages' default "legacy" build) otherwise skip dot-folders, so `.well-known/security.txt` returned 404. Do not delete it.

## 1.1.0

- Add `marin.yml`, a machine-readable project manifest (owner, status, `marin-ui`/template versions) using the same `APP_NAME`/`APP_DESCRIPTION`/`APP_OWNER`/`APP_REPO` placeholder convention as `index.html` and `README.md`.
- Add `AGENTS.md`, documenting the template repo itself for anyone or any agent working on the template directly. New apps get their own app-shaped `AGENTS.md` as part of the build workflow, not a copy of this one — see `marin-skills/marin-app-builder/SKILL.md`.

## 1.0.0

- Initial template: starter `index.html` shell, `assets/app.css` and `assets/app.js`, vendored `marin-ui` bundle, `docs/development.md`, PR template.
