# Learn with YOU
Run python train.py, node test.cjs and node lesson-test.cjs. Browser, hosted Colab and human trials pending. Preserve slope.html.
Module 1 complete (4/72). Navigation and progress backup added. 3 challenges and 50 score checks passed. Next module 2.
Module 2 complete (10/72). 9 challenge tests passed. Chrome lesson 2 click and 360px width verified. Next algorithms.
Module 3 and project 1 complete (15/72). Chrome solved all 15 at 360px without overflow. Next Colab.
Module 4 complete (21/72). Start notebook cells ran locally. Next Python matching.
Module 5 and project 2 complete (28/72). Match cells ran locally. Next visual linear algebra.
Module 6 complete (34/72). Matrix cells and 33 challenges passed. Next data splits.
Module 7 complete (39/72). 38 challenges passed. Next derivatives.
Module 8 complete (46/72). 45 challenges passed. Next L/T training.
Module 9 and project 3 complete (52/72). Learn cells and 51 challenges passed. Next A-Z.
Module 10 (60/72). Four numerical gradient checks passed on synthetic examples. Next tuning.
Module 11 (66/72). Three validation trials completed. Next export and browser app.
Module 12 and project 4. All 72 lessons implemented as a first draft. Chrome 360px all answers, reload, keyboard demo, model import and 51 Python/browser parity inputs passed. Run python parity.py then node browser-test.cjs (Chrome + Playwright). Synthetic test 377/390. Next review novice scaffolding, writer workflow and accessibility. Real handwriting benchmark, hosted Colab and human trials pending.
Add interactive two-input network and writer-file integration test. Three simulated writers passed; Chrome suite passed again. Next QA: progress backup roundtrip, keyboard accessibility, beginner explanations and hosted deployment status. Do not pause before completing feasible QA.
Verify progress export/import, keyboard slider, writer add/undo and invalid model rejection in Chrome. Next scheduled run: improve beginner walkthrough of backprop and tuning visuals, verify hosted links if accessible, review accessibility. No human handwriting benchmark yet.
Trace one gradient numerically in lessons 58–60. Chrome suite passed. Next tuning visuals and accessibility review.
Story redesign: index.html is the primary 18-chapter Bangla tea-shop narrative. Keep practice.html optional. Story.ipynb bridges two weights to Python. Node simulated DOM checked all scenes, training and TEA. Browser binary unavailable here. Next run story-test.py with Playwright Chromium or CHROME_PATH, inspect phone layout and improve narrative continuity. Preserve story-first direction.
Chromium 133 story-test passed at 320/360/390/1200 including both weight steps, TEA and legacy link. Expanded chapter 11. If browser missing, npm @sparticuz/chromium 133 bin/chromium.br decompress via Node zlib and set CHROME_PATH. Next inspect screenshots, keyboard and touch, deepen later story. Human trials and hosted Colab pending.
Chapter 15 traces squared loss through the chain rule. Chromium story-test passed touch forward at 320/360/390, Enter at 1200, heading focus and keyboard gradient example. Reviewed chapter 15 screenshot at 320. Next audit notebook execution, data permissions and validation/test separation. Real devices, screen readers, hosted Colab and human trials pending.
Ran all 50 code cells in seven notebooks in isolated directories (local Python/NumPy). Network uses original embedded synthetic glyphs by default; real writer permissions must be obtained from contributors. Three fixed-seed learning-rate trials selected by validation loss before one final synthetic evaluation (377/390). Reject conflicting labels for identical normalized writer images; valid simulated writer workflow and conflict regression passed. Story test and 71 scripted challenges passed. Next inspect remaining interactive lesson coverage and drawing accessibility. Hosted Colab, real handwriting, physical devices, screen readers and human trials pending.

Replaced the tea-shop setting throughout the 18-chapter homepage with Robert and Nila at the science fair. Added chapter-specific field notes, an editable count experiment, a reader guide and LAB finale. Simulated DOM exercised all 18 scenes; bundled model decoded L A B. Updated Story notebook and browser expectations. Fresh browser/mobile rerun, hosted Colab and human trials pending.

Science fair story passed Chromium 133 at 320/360/390/1200px. Added touch and keyboard pixel toggles checking 9 → 8 → 9 and accessible pressed state. Next review remaining lesson interactions and inference preprocessing. Physical devices, screen readers, hosted Colab and human trials pending.

Chapter 17 now compares a small L drawn at opposite edges and its centered binary grid before opening the notebooks. Chromium 133 passed story-test.py at 320/360/390/1200 including both positions. Next audit actual preprocessing parity on translated glyphs and coverage of all 72 practice lessons. Human trials and hosted Colab remain unverified.

Compared actual notebook preprocessing and browser centering cell by cell for 63 inputs, including the small story L at all 12 translations. All 26 scores agreed within 8e-15. Browser practice suite and four-width story suite passed. Next audit lesson-specific predictions, feedback and hints across the 72 lessons. Physical devices, screen readers, hosted Colab, real writers and human trials pending.

Module 8 lesson 45 now lets readers hold the second weight fixed at 2 while changing the first, predicting loss and inspecting the partial derivative. Chapter 10 connects its one-weight plot to the T card. Verified keyboard interaction and layout at 320/390/1200px, four-width story suite and 71 scripted practice answers. Continue substantive review of remaining modules. Hosted Colab, screen readers, physical devices, real handwriting benchmark and human trials pending.

Added glossary.html (35 Bangla terms with examples) and linked it from story, practice and README. Network notebook now opens with a step map, explains forward, backward, batches and early stopping line by line, shows validation loss per learning rate and adds a batch-size tuning exercise. Rewrote chapters 11, 13, 14 and 15 in shorter steps with worked numbers (softmax 2,1,0 example; three-step chain rule). Chromium story-test passed; all notebook cells, test.cjs, lesson-test.cjs, parity.py and writer-test.py passed.

Added book/: "জব্বার মিয়ার AI পাঠশালা", a 13-chapter story-driven Bangla ML book (static HTML built from book/src/*.md by book/build.py) with inline SVG diagrams, worked numbers, exercises and a companion Colab notebook book/jabbar.ipynb. Every code block and printed result was run (NumPy, scikit-learn digits, PyTorch); final digits model 98.3% on held-out test. All pages fit at 390px.

Platform: book home is now the site root (index.html, built by book/build.py); the old Robert story moved to story.html with links updated. Added 7 deep-dive topic pages (book/src/topics) linked from chapters via "আরও গভীরে যাও", a sidebar section, per-page "পড়া শেষ" progress in localStorage with a progress bar and continue link on the home page. Topic code added to book/jabbar.ipynb; all cells run. story-test, test.cjs, lesson-test.cjs, browser-test.cjs passed; all pages fit at 390px.
