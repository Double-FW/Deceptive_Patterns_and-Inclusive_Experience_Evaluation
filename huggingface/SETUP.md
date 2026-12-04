---
title: "Hugging Face sync setup"
version: "1.0.0-draft"
author: "Double FW Ltd"
date: "2026-12-04"
language: "en-GB"
repository: "Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation"
artifact_type: "operational_setup"
use_case: "one-way export of approved public guidance"
license: "MIT"
status: "draft_for_owner_review"
---

# Sync the evaluation repository to Hugging Face

This is a one-way export from the public [GitHub repository](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation) to the existing [Hugging Face dataset](https://huggingface.co/datasets/GarethFW/Deceptive_Patterns_and_Inclusive_Experiences). The allowlist in [export-config.json](export-config.json) contains 41 reviewed Markdown and JSON files, including guidance, schemas and explicitly fictional examples. It does not fetch linked pages, private repositories or scripts. Review a new file and add it to the allowlist before exporting it.

The publisher preserves unrelated destination files and dataset visibility. The first publication replaces only an absent, empty or exact MIT starter card. If existing managed files or a different card lack matching provenance, it stops without a write. The dataset's visibility controls who can read the exported content.

## 1. Create a Hugging Face token

1. Open [Hugging Face access tokens](https://huggingface.co/settings/tokens) while signed in as GarethFW.
2. Select **Create new token** and **Fine-grained**. Give it a recognisable name such as `deceptive-patterns-github-sync`.
3. Restrict repository permissions to `GarethFW/Deceptive_Patterns_and_Inclusive_Experiences`. Grant the permissions needed to read the dataset and write its repository contents. Create the token and copy it.

**Expected outcome:** The token can read and update this dataset. Never put the token in a file, commit, issue, log or chat.

## 2. Add the GitHub secret and variable

1. Open [GitHub Actions secrets](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/settings/secrets/actions). Select **New repository secret**. Set the name to `HF_TOKEN`, paste the token into the secret field and save it.
2. Open [GitHub Actions variables](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/settings/variables/actions). Select **New repository variable**. Set the name to `HF_DATASET_ID` and its value to `GarethFW/Deceptive_Patterns_and_Inclusive_Experiences`. Save it.

**Expected outcome:** The secret name and variable are listed. GitHub keeps the secret value hidden.

## 3. Review and merge the sync pull request

Open the [repository pull requests](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/pulls), review the sync change and merge it when satisfied. The owner decides when to merge.

| File | Purpose |
|---|---|
| [huggingface-sync.yml](../.github/workflows/huggingface-sync.yml) | Tests, builds and publishes manually or weekly. |
| [export-config.json](export-config.json) | Fixes the destination and approved source files. |
| [requirements.txt](requirements.txt) | Declares the publishing library. |
| [sync_huggingface.py](../scripts/sync_huggingface.py) | Builds and publishes the dataset. |
| [test_sync_huggingface.py](../tests/test_sync_huggingface.py) | Tests source handling and destination safeguards. |
| [SETUP.md](SETUP.md) | These instructions. |

**Expected outcome:** These files are on the default branch. Merging does not run an immediate publication; the first run is manual or scheduled.

## 4. Run and verify the first sync

1. Open [Sync deceptive patterns evaluation dataset](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/actions/workflows/huggingface-sync.yml).
2. Select **Run workflow**, choose **main**, then select **Run workflow**. Open the new run and its **publish** job.
3. Check that tests, build and publish succeed. The build log reports the source commit and document and section counts.
4. Open [Hugging Face Files and versions](https://huggingface.co/datasets/GarethFW/Deceptive_Patterns_and_Inclusive_Experiences/tree/main). Check `README.md`, `LICENSE`, `documents.jsonl`, `knowledge_chunks.jsonl`, `provenance.json`, `record_schema.json` and `export_manifest.json`.
5. Compare `source_commit` in `provenance.json` with the build log. A repeated run at the same commit should say the dataset is already up to date.

**Expected outcome:** The run is green and the dataset identifies the GitHub source revision. Dataset Viewer processing may take time. GitHub remains the authoring source; existing downloads and downstream models do not update automatically.

## 5. Check the weekly run

The scheduled run is Monday at **07:23 UTC**: 07:23 GMT or 08:23 BST. Check the [workflow history](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/actions/workflows/huggingface-sync.yml) for a successful scheduled run. GitHub can delay scheduled jobs.

## If a run fails

- **Workflow missing:** check that the pull request was merged, the file is on `main` and Actions is enabled.
- **Destination mismatch:** check that `HF_DATASET_ID` exactly matches the value above, without a URL or trailing slash.
- **Token or HTTP 401/403:** check `HF_TOKEN`, its dataset scope and its read/write permissions.
- **Existing card or provenance needs review:** no write was made. Inspect the destination and its history before deciding what to do.
- **Source visibility or licence changed:** the publisher stops. Review the source before changing the workflow.
- **Destination changed during upload:** inspect the latest destination commit and start a new run.
