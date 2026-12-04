Read-only inspection is complete. There are **191 existing question takeaway files and 3 full-exam takeaway files** to process.

The approved implementation will follow this plan:

1. **Create an isolated test harness.**

   Store all new code under:

   ```text
   tests/historical_takeaway_refresh/
     runner.py
     concept_review.py
     link_completion.py
     markdown_patch.py
     test_refresh.py
   ```

   The harness will support preview and explicit apply modes. Normal unit-test discovery will operate on fixtures and temporary copies, without editing real exam outputs. The existing model-evaluation folder is excluded.

2. **Inventory and protect the existing files.**

   Map each question takeaway to its original source question and its occurrence in the full-exam file. Record hashes before editing.

   Only these Markdown section bodies are eligible for changes:

   - `CS Concepts`
   - `Agentic Engineering Concepts`
   - `Links`

   Preserve Situation, Solution, Recommendations, artifact links, section order, and other content. Existing evidence JSON and evidence Markdown remain historical records.

3. **Reclassify only the existing concept terms.**

   Give the model the two existing concept lists and the current category definitions. It will not receive the other takeaway sections for rewriting.

   Enforce these constraints with code:

   - Every resulting term must come from the original combined concept lists.
   - Preserve each retained term’s wording.
   - Move terms to the correct category.
   - Remove terms confidently classified as belonging to neither category.
   - Deduplicate terms without placing the same concept in both categories.
   - Permit either or both categories to be empty.
   - Flag ambiguous classifications instead of silently guessing.

   Process **agentic concepts → immediate review → CS concepts → immediate review**. The second stage considers terms remaining after the reviewed agentic classification.

4. **Complete missing links deterministically.**

   Create a test-local wrapper around the existing indexed link extractor. For each question, compare the source’s complete link set with its takeaway Links section.

   Add missing source links with their source titles, URLs, and section labels. Preserve existing links; report duplicates or unexpected links rather than silently deleting them. Prevent links from neighbouring questions entering the result.

   Add no link verification scores.

5. **Patch question files and full-exam files consistently.**

   Use one reviewed classification and one link-completion result per question. Apply that result to both its individual takeaway and its full-exam occurrence—never classify them independently.

   Patch only the permitted spans. Preserve encoding, line endings, and bytes outside those spans. Missing or duplicate question boundaries must stop that file’s update.

   Existing concept scores describe the earlier classification. Label them as historical within the affected concept sections; do not present them as scores for the new classification or change their numeric values.

6. **Validate, apply, and retain an audit trail.**

   Before real edits, test:

   - Terms moving in either direction.
   - Removal of unrelated terms.
   - Empty categories and detected omissions.
   - Duplicate handling and rejection of newly invented terms.
   - Missing-link completion and question isolation.
   - Consistency between individual and full-exam files.
   - Byte preservation outside permitted sections.
   - Safe reruns and interrupted-write recovery.

   After validation, apply through staged atomic writes with rollback protection.

   Keep a compact durable receipt in `State/migrations/historical_takeaway_refresh.json`. It will record decisions and hash transitions. This is necessary audit data, not temporary staging. Update only the operational Markdown hash entries needed for resumption; preserve historical telemetry and evidence.

7. **Reconcile conflicting, duplicate, and obsolete rules.**

   | Issue | Resolution |
   |---|---|
   | General generation permits finding new concepts; this operation prohibits additions. | Add a migration-specific rule limiting output to existing terms. |
   | Historical JSON is normally the rendering source. | Treat these edits as an explicit Markdown correction; preserve historical JSON and record the divergence. |
   | Old scores could appear to validate moved concepts. | Identify affected concept scores as historical. |
   | “Unit test” normally excludes production edits. | Separate fixture tests from an explicit apply operation. |
   | Duplicated questions appear in individual and full files. | Compute each decision once and apply it consistently. |
   | Earlier cleanup prohibited broader Markdown edits. | Supersede that restriction only for this approved concept/link migration. |

   Record these resolutions in the prompt, rule ledger, and changelog before application.

8. **Delete temporary files and resume unfinished exams.**

   Remove temporary copies, backups, model-response staging, and intermediate reports after successful validation. Retain the test code and durable migration receipt.

   Reconcile the stale blocked Exam 3 range: all 53 question files exist, so complete any outstanding validation or compaction bookkeeping without regenerating them.

   Then resume **Full Practice Exam 5 at Question 32**, preserving completed Questions 31 and 34. Its missing questions are **32, 33, and 35–53**. Continue with unfinished Exams 6 and 2 through the existing scheduler, using Terra/low, immediate field reviews, deterministic links, and the established asynchronous batches.

**I’ll wait for your approval before creating code or editing files.**
