# Mineclonia Arabic — Handoff

## Repository state

- Repository: majd7772233-a11y/Mineclonia-Arabic.
- Default branch: main.
- Current main HEAD at handoff preparation: 8b85140ed73b509e0e7f1fe0bd8ed22a50e25220.
- PR #1 was merged successfully.
- Main push workflow: Run #127 / 52706995635.

## Validated build evidence

PR Run #126 / 52705087944 passed completely on c240da7:
- Catalog, gettext, Lua, and C++ test-registration checks passed.
- Mineclonia translation package generated and checksum validated.
- Linux and Windows clients built and packaged.
- TestArabicTextLayout: 18/18 on both.
- TestFileSys: 16/16 on both.
- Windows and Linux Artifacts were downloaded and inspected; executable, Arabic fonts, license files and resources were present.

Main Run #127 currently:
- Scheduling validation: success.
- Catalog/Lua validation: success.
- Translation package: success.
- Windows and Linux are still running vcpkg manifest dependency installation.
- The main-only Release job has not run yet.

## Final installer documentation refinement

A prepared source blob updates tools/build_tr_package.py (blob 2c07751d65f541fd86a454db4933ecfdcf740ee9). It replaces the generated INSTALL_ARABIC.txt with clear steps to download/extract the Arabic Luanti client, select Arabic, install Mineclonia, merge mods, and update/remove the translation. The text avoids historical compatibility notes and internal maintenance history.

After Run #127 finishes:
1. Commit the builder update and release-readiness/worklog/state documentation on main as a child of 8b85140.
2. Let the main workflow build Windows, Linux and translation packages again.
3. Inspect the generated INSTALL_ARABIC.txt inside the new translation Artifact.
4. Verify main's stable Release mineclonia-arabic-native-v1.0.0 and all Windows/Linux/translation/checksum assets.
5. Update the clean local checkout D:\MyApps\Mineclonia-Arabic using fast-forward only, if Desktop Commander remains available.
6. Leave D:\Programs\Luanti Portable Test and all Mineclonia worlds untouched.

## Local device

DESKTOP-QOQVGNI was reachable. D:\MyApps\Mineclonia-Arabic was clean on main at old HEAD a738a6b when last checked. No local project or game data was modified.
