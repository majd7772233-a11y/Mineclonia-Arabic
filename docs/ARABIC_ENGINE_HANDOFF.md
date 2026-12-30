# تسليم دعم العربية في محرك Luanti — نقطة الاستئناف الرسمية

التاريخ: 2026-11-12
Repository: majd7772233-a11y/Mineclonia-Arabic
Branch الوحيد: work/arabic-engine-support
رأس تنفيذ Workflow/Lua: 69c62784baf96e3456239d5b954055be5e855501
main المفحوص: a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d (لم يُعدّل).
Run الأخير: #109 / 43212062926 على SHA 69c62784baf96e3456239d5b954055be5e855501 — completed/success.

## ما اكتمل

- أُصلح Workflow في commit 69c62784baf96e3456239d5b954055be5e855501: أربع Jobs فريدة sanity/catalog/Linux/Windows؛ أزيلت المقاطع اليتيمة والتعريفات المكررة؛ اكتملت شروط Bash وPowerShell.
- صُحح double escaping في tools/validate_lua_syntax.py.
- حُفظ cancel-in-progress=true وvcpkg cache restore/save في Linux وWindows.
- Run #109 نجح بكل وظائفه الأربع.
- catalog: 245/245 builtin keys و1,575/1,575 gettext translations؛ 0 empty و0 fuzzy.
- msgfmt: success.
- Lua parser: 210 ملفات builtin عبر الشجرتين.
- Arabic source validator: 17 declarations / 17 registrations / 17 definitions.
- Linux وWindows: CMake configure، client build، اختبار TestArabicTextLayout (17/17 و0 failures)، install/package/upload — كلها success.
- Linux artifact ID 13941099252، SHA-256 `8c845dcb78a8c7d1d201da457b54178582326c31b47d952eab6a25bc292a5999`.
- Windows artifact ID 13941743588، SHA-256 `112edd28d9dbbf8e2694198317a912afb97a0f4db8e4e4a482cceee17cf897d6`.

## Run #109 وروابط الحزم

Run: https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43212062926

- Linux ZIP/tar.gz artifact: https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43212062926/artifacts/13941099252
  - ID 13941099252; 22,718,197 bytes; SHA-256 `8c845dcb78a8c7d1d201da457b54178582326c31b47d952eab6a25bc292a5999`.
- Windows ZIP artifact: https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43212062926/artifacts/13941743588
  - ID 13941743588; 20,672,848 bytes; SHA-256 `112edd28d9dbbf8e2694198317a912afb97a0f4db8e4e4a482cceee17cf897d6`.

## ما لم يختبر بعد

- لم يُشغّل المستخدم Windows artifact على جهازه بعد.
- لا يوجد إثبات فعلي حتى الآن لاختفاء خطأ قائمة Lua أو تحذيرات SHA-256 على جهاز المستخدم.
- clipboard copy/cut/paste، mouse drag، Shift selection، Ctrl+Left/Right، Ctrl+Backspace/Delete بالنص المختلط، scrolling، clipping، shadows، centering/alignment، emoji، supplementary Unicode وcombining marks تحتاج اختبار GUI.
- Android مؤجل إلى ما بعد استقرار Desktop.

## نقطة التوقف التالية بدقة

1. استخدم Windows artifact 13941743588 كحزمة كاملة مستقلة؛ لا تنقل exe وحده إلى تثبيت قديم.
2. شغّل التطبيق وافتح القائمة الرئيسية.
3. افتح Settings > Language وتحقق من ظهور العربية واختيارها.
4. التقط log جديداً وابحث عن `Failed to load and run script` و`No SHA256 known for builtin file`. لا تفترض اختفاء التحذير قبل وجود log المستخدم.
5. ابدأ اختبارات التحرير التفاعلية المذكورة أعلاه، ثم Rendering GUI.
6. إذا ظهر فشل جديد، اقرأ السجل والكود المحيط أولاً، وجمّع الإصلاحات مع توثيق Markdown في commit واحد. لا تدفع أثناء CI بسبب cancel-in-progress=true.

هذا التحديث بعد Run #109 توثيقي فقط؛ لا يعدل كود المحرك أو Workflow.


## فحص الـArtifacts بعد التنزيل

بعد Run #109 تم تنزيل الحزمتين وفحصهما بشكل مستقل:
- Linux Artifact 13941099252: SHA-256 المنزّل يطابق `8c845dcb78a8c7d1d201da457b54178582326c31b47d952eab6a25bc292a5999`. الأرشيف سليم، وELF يعمل من جذر الحزمة، و`--version` يعرض Luanti 5.17.0. `ldd` بلا مكتبات مفقودة.
- من نفس الحزمة المستخرجة، نجح `TestArabicTextLayout` بنتيجة 17/17 وصفر إخفاقات.
- ملف builtin الخاص باختيار اللغة وخط Noto والترخيص موجودة.
- Windows Artifact 13941743588: SHA-256 المنزّل يطابق `112edd28d9dbbf8e2694198317a912afb97a0f4db8e4e4a482cceee17cf897d6`، وZIP الداخلي سليم، ووجدت exe وDLLs وbuiltin وخط Noto والترخيص. لم يتم تشغيل exe على Windows في هذه البيئة.

## نقطة الاستئناف الآن

1. Windows artifact 13941743588 هو الخطوة التالية على جهاز المستخدم: استخرج الحزمة كاملة وشغّل `bin/luanti.exe` منها.
2. افتح القائمة الرئيسية ثم Settings > Language، واختر العربية.
3. احتفظ بسجل تشغيل جديد؛ لا تعتبر Lua menu error أو SHA warnings منتهية قبل التحقق من السجل.
4. استكمل اختبارات clipboard round-trip وmouse drag وShift selection والتنقل والحذف المختلط، ثم Rendering GUI.
5. لا تبدأ Android قبل استقرار Desktop.

## 2026-11-12 — Windows portable profile work

Starting point: 01a3dbbb196da678448211f818f9f5ab0a99f8d0 on work/arabic-engine-support. The protected main head checked before edits was a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d.

The Windows RUN_IN_PLACE profile is being separated from the app/share root:
- share stays at the Luanti package root.
- user data moves to <package>/Minetest.
- path_cache remains under path_user.
- Windows config search is restricted to Minetest/minetest.conf.
- Existing %APPDATA%/Minetest is copied on first launch using a staging directory; the source remains untouched. If the portable directory already exists, no automatic merge occurs.

The batch also adds a portable path unit test and Windows package integration test in the build workflow. TestFileSys is expected to report 14 tests on both platforms.

**Validation status:** not built or run yet. Workflow YAML, PowerShell and C++ still need preflight and the full CI run. Do not claim the application is portable until the Windows smoke test and the user's Windows GUI acceptance both pass.

**Next step:** inspect the final diff, run available YAML/Bash/PowerShell/C++ preflight, re-check branch refs, commit all code and Markdown together, then wait for one complete CI. After CI, test the Windows artifact on the user's computer.

## Handoff update after Run #110

Run #110 (43231076763) for commit 3ca51d4b8ffeb8f06bec4a3a52aa761310d1c427:
- Linux build, Arabic tests 17/17, TestFileSys 14/14, install verification and artifact upload passed.
- Windows configure/build, Arabic tests 17/17, TestFileSys 14/14 and install/runtime DLL checks passed.
- Windows packaging failed only in the package smoke step, during a duplicate TestFileSys invocation from the copied install tree. Its process output was empty in the job log; do not claim a specific C++ or migration root cause from this.
- The first packaged `--worldlist=path` process returned exit code 0.
- Linux artifact exists (ID 13950892008); Windows artifact was not uploaded.

The follow-up workflow correction removes only the duplicate package-level TestFileSys invocation. It keeps the mandatory build-tree TestFileSys checks on both platforms and strengthens the actual package probe with first- and second-launch world discovery, migrated-file content checks, and AppData immutability.

Next: inspect the exact patch, verify branch/main refs, commit the correction with all documentation in the same commit, then inspect the new CI run. If Windows smoke passes, inspect Artifact ID, size and digest before giving the Windows ZIP to the user.


## Handoff after Run #111 — fix the Windows smoke harness and advance the portable audit

Run #111 (43236622672, HEAD bb3df102f129b2ef11b50f16911f292e20881f74) compiled and tested both native targets. Linux passed TestArabicTextLayout 17/17, TestFileSys 14/14, package checks, and upload (Artifact 13953262107; 22,719,344 bytes; SHA-256 86dd6ecab7085bcde58b03fbd2225e347bed4326e86c46753fbf28070bc6889d). Windows passed configure/build, 17/17 Arabic tests, 14/14 FileSys tests, install and DLL checks, but failed the package smoke test because it expected stdout from a Windows GUI executable linked with `/SUBSYSTEM:WINDOWS`. The process returned 0 and output was empty; the script stopped before checking the copied profile. Do not describe this as a proven migration bug. No Windows artifact was uploaded.

This follow-up changes the package test to rely on exit codes and on-disk content, adds a 15th TestFileSys case to verify that the actual world/game discovery functions use a path_user containing spaces, and tests both first-run migration and the existing-profile/no-merge case from package directories containing spaces.

Next steps after this commit:
1. Re-fetch live refs; only move `work/arabic-engine-support` from the expected previous SHA, and leave `main` untouched.
2. Run one full CI workflow. Check catalog validation, configure/build, TestArabicTextLayout 17/17, TestFileSys 15/15, Windows smoke checks, and both artifact uploads.
3. If Windows fails, diagnose the exact failed assertion and do not weaken assertions just to make CI green.
4. After CI success, provide the newly uploaded Windows artifact and request real-device Phase 4 acceptance. Test Content tab downloads, creating worlds, config/log/screenshot/cache paths, no new AppData writes, and a removable/non-system drive.
5. Do not move to font/UI or RTL rendering work until portable-profile acceptance is verified. Android stays deferred.


## Handoff after Run #112 — fix the command-line option form

Run #112 (43245244962; HEAD cc9ff808542bafd0d5849203684798d74eaf2fcf) confirms the new 15-test C++ suite compiles and passes on both hosts: Windows TestArabicTextLayout 17/17 and TestFileSys 15/15; Linux passed the same suites plus package install/upload. Linux Artifact 13957061595 (22,727,482 bytes; SHA-256 660232c9ddeae37fabe2e9a2264be3fa0d0493145b96c8da8cfd76a0306a756f) is available. Windows package smoke failed because `--worldlist=path` is not valid syntax for this engine; the parser expects `--worldlist path` as two arguments and logged `Unknown command-line parameter "--worldlist=path"`. The app therefore never reached path initialization or profile migration, and the missing config check was expected. No Windows artifact was uploaded.

The current workflow correction replaces all three invocations:
- first launch: `& $probeExe --worldlist path`
- second launch: `& $probeExe --worldlist path`
- existing-profile launch: `& $existingProbeExe --worldlist path`

Next steps:
1. Re-check live refs; commit the workflow syntax correction together with the Run #112 Markdown updates, fast-forwarding only `work/arabic-engine-support`.
2. Wait for the new full CI run to finish. Confirm TestFileSys 15/15 on both hosts, Windows first-run migration and second-start filesystem assertions, existing-profile/no-merge, AppData file hashes, and Windows artifact upload.
3. If the smoke still fails, diagnose the exact command output and filesystem state; do not weaken assertions.
4. After successful upload, provide the Windows ZIP and continue Phase 4 real-device acceptance: ContentDB download, world creation, config/log/screenshot/texture/cache paths, no new AppData writes, and removable/non-system drive.
5. Keep font/UI work deferred until the portable-profile acceptance is complete.


## Handoff after Run #113 — normalize Windows profile path and avoid staging collisions

Run #113 (43247942695; tested HEAD e0b1fc5bf517f216523f5a53d3d6b049673432d0) passed catalog validation and the complete Linux build/test/package/upload job. Linux TestArabicTextLayout 17/17; TestFileSys 15/15; Artifact 13957134160 (22,723,769 bytes; SHA-256 9b4178bba4ac2e284e51b85b170a3311b5d8f4adb753cd9323be6f67eb290ee6). Windows configure/build, Arabic tests 17/17 and FileSys 15/15 passed, but its package smoke failed after the valid `--worldlist path` command reached initialization. The engine reported an already-existing fixed staging path `...in\..\Minetest.migration-tmp`, could not activate the portable profile, and the later file check found no `minetest.conf`. The origin of the already-existing stage was not proven. No Windows artifact was uploaded.

The current corrective batch:
- normalizes existing share paths with `fs::AbsolutePath()` before appending the portable `Minetest` directory, eliminating the executable-derived `bin/..` components from the writable profile path;
- uses a process-specific sibling staging path with collision suffixes, preserving any old staging directory;
- includes the underlying rename error in logs;
- tests the `bin/..` normalization in TestFileSys;
- cleans CI install/probe paths and seeds a known old-style staging directory whose marker must remain unchanged, while confirming no newly generated staging directory remains after migration.

Next:
1. Re-check refs before writing. Only advance `work/arabic-engine-support` from the recorded expected HEAD; keep `main` unchanged.
2. Review the complete code/workflow/docs diff; run YAML/source/static preflight.
3. Run one full CI. Verify 15/15 TestFileSys on Linux and Windows; the Windows package must migrate all synthetic AppData files, preserve the stale-stage marker, leave no PID staging folder, keep AppData hashes unchanged, pass the existing-profile/no-merge case, and upload the Windows artifact.
4. On failure, inspect exact log/error code; don't weaken assertions or delete unknown data.
5. If CI succeeds, provide the Windows ZIP and continue Phase 4 real-device acceptance. Keep font/UI work deferred until portability is accepted on the actual Windows machine.

## Handoff after Run #114 — isolate missing root-level config copy

Run #114 (43289640898; tested HEAD 334f6fba00c9a093b2e5511a2987f45aab91296e) passed the full Linux job, including TestArabicTextLayout 17/17, TestFileSys 15/15, package and upload. Linux Artifact 13976243943 (22,728,834 bytes; SHA-256 5966c9a2f7be474973eaa12881970ae71778b76a8aee77b6549f8d933a5ef1bb) exists. Windows configure/build and both C++ suites passed (17/17 and 15/15). Windows --worldlist path ran twice and printed the world inside the portable profile. The smoke test then failed because Minetest/minetest.conf was absent. No Windows Artifact was uploaded.

Current evidence says world discovery is using the portable path, but the complete root profile copy remains unverified. The workflow did not emit a full source/target file inventory, so do not infer the cause of the missing config yet.

The current patch adds:
- testCopyDir() as TestFileSys case 16, verifying a root minetest.conf and a nested world.mt are copied with exact contents under paths containing spaces;
- the expected TestFileSys summary 16/16 on both CI hosts;
- a preflight assertion that the synthetic AppData config exists before process launch;
- missing-file diagnostics that print the missing list and full source/destination inventories.

Next:
1. Re-fetch live refs and preserve the new HEAD; do not touch main.
2. Commit the test/workflow/doc updates atomically.
3. Run one complete CI. Check Linux and Windows build, Arabic 17/17, FileSys 16/16, then Windows package migration, stale staging, AppData hashes, no-merge and artifact upload.
4. If the new diagnostic says minetest.conf was seeded but not copied while root-level CopyDir test passes, trace the path/fixture used by the migration function before changing production code.
5. Continue Phase 3 until the Windows artifact uploads; then ask for real-device Phase 4 acceptance. Keep font/UI work deferred.

## Handoff after Run #115 — trace the profile copy and match CopyDir's staging conditions

Run #115 (43297133596; HEAD dab127e225c2083f37255ed4d829d207506aad4d) passed catalog validation and Linux/Windows configure/build. Both hosts passed TestArabicTextLayout 17/17 and TestFileSys 16/16. Linux package/upload passed (Artifact 13979992497; 22,730,451 bytes; SHA-256 6f00827ab6f3de6dca56f195e857881116993271838d03c279d6ec4b0685c579). Windows package smoke still failed; no Windows artifact was uploaded.

The synthetic AppData source contained four verified files. The packaged executable ran twice with valid `--worldlist path` syntax and printed a world under the portable `Minetest/worlds` path. The post-launch assertion nevertheless found all five required files missing and a zero-file destination inventory. Run #115 did not enable trace output, so the reason remains unresolved. Do not weaken these assertions.

The current batch changes only the test harness and a unit test:
1. Pre-create the test destination before `fs::CopyDir()`, matching the actual migration flow where the staging directory exists before the copy call.
2. Launch each Windows profile scenario with `--trace --worldlist path` and capture combined output. This should expose info/verbose/trace logging from path initialization and file copy operations (including the per-file CopyFileEx traces) before `worldlist` returns.
3. If any expected file is still missing, print PowerShell and .NET file inventories plus directory inventories independently.

After CI, inspect the trace and determine whether the application skips migration due to an existing profile, whether CopyDir sees the source entries, whether CopyFileEx succeeds, and whether rename activation reaches the final path. Change production migration code only after those facts identify the cause. Phase 3 remains open until Windows smoke and upload pass; then continue real-device Phase 4. Keep fonts/UI deferred.


## Handoff after Run #116 — automated portable phases complete; Windows device test next

Current tested source HEAD: `b0c486db3a0960c7779c2f341198fe267356f61b` on `work/arabic-engine-support`. Protected `main` remains `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d`.

Run #116 (ID 43376273868) completed successfully. Scheduling and source/catalog validation passed. Linux Job 131723573700 and Windows Job 131723573694 both passed configure/build, TestArabicTextLayout 17/17, TestFileSys 16/16, install/package and artifact upload.

Windows trace proves the first-launch profile migration copied cache marker, game.conf, root minetest.conf and world.mt using CopyFileEx into a unique process-specific staging folder, then activated the portable Minetest profile. The second launch used the portable profile. All file-content and cache tag checks passed; the legacy AppData file hashes were unchanged. The stale fixed-name staging marker survived, the new process staging directory was cleaned, and the existing-profile/no-merge scenario passed. Package paths containing spaces and direct world/game discovery checks also passed.

Artifacts:
- Windows Artifact 14015073206 — 20,682,182 bytes — SHA-256 66e58c0a28de9b99215fb348a70f80a77a7f186875b6b97646119e348bf32ecc.
- Linux Artifact 14014987601 — 22,731,184 bytes — SHA-256 d9ee80d7af0a291bc83479870598634b530f68b301818c903efdd83e6c7428d9.
- The actual inner Windows ZIP has been extracted and validated locally: `luanti-arabic-windows-x64-portable.zip`, 20,792,245 bytes, SHA-256 b14c92260b6c9a315f63594d71c5008df24a95a229f8bf4d6b7bd33d65bd146f.

**Phase 1, Phase 2, Phase 3 and all automated Phase 4 checks are complete.** The remaining task is actual Windows acceptance. Extract the full ZIP into a new empty folder, preferably one containing spaces and outside the existing installation. Launch `bin/luanti.exe`. Do not delete or rename the existing `%APPDATA%/Minetest` profile: the first-launch migration must copy it and leave the source intact. Confirm the new `Minetest` folder is next to the package's bin directory. Then verify Content tab download, create a world, save settings, inspect logs/screenshots/texture packs/cache output, confirm no new writes under AppData, and if practical test from a non-system/removable drive. Record the result and any logs before beginning font/UI work. Never merge the working branch into main without the user's explicit direction.


## Handoff after Run #117 — restore the tested portable migration baseline

Current branch before the corrective commit: `work/arabic-engine-support`, HEAD `efbf5dc3b1d73b99df3ec1a14a30666540d729ca`. Protected `main` remains `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d`.

Run #117 (43382276907) failed in the Windows package step only. Windows configure/build and Arabic 17/17 plus TestFileSys 14/14 passed. The first `--worldlist=path` launch returned, but the workflow captured no console output from the Windows GUI executable and failed its stdout match before inspecting disk contents. Linux passed and uploaded Artifact 14017277623; Windows upload was skipped. Do not infer a migration CopyDir failure from this log.

A comparison against the passing Run #116 HEAD (`b0c486db3a0960c7779c2f341198fe267356f61b`) found a later commit had removed path normalization, process-specific collision-safe staging, CopyDir/path regression tests (16 cases), and trace/filesystem-based assertions.

The current corrective commit restores exactly these four files from the Run #116 tested HEAD:
- `luanti/code/src/porting.cpp`
- `luanti/code/src/porting.h`
- `luanti/code/src/unittest/test_filesys.cpp`
- `.github/workflows/build-luanti-arabic-engine.yml`

Next: run one complete Run #118 against the restored commit. Require both Linux and Windows configure/build, Arabic 17/17, FileSys 16/16, Windows trace/file-content/AppData/staging/no-merge checks, and both artifact uploads. If the run passes, provide that Windows artifact and resume real Windows 10 acceptance. Do not modify `main`, create branches, or start UI/font work before the user's filesystem workflow is tested.


## Handoff after Run #118 — automated portability accepted; real Windows use next

Tested source/workflow commit: `8896f0f3eaa7ca19a97bd0cfcfcfac5a05bf7192` on `work/arabic-engine-support`. Protected `main` remains `a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d`.

Run #118 (43385926666) completed successfully. All four Jobs passed. Linux Job 131754594968 and Windows Job 131754595207 passed CMake configure/build, TestArabicTextLayout 17/17, TestFileSys 16/16, package install and upload. Catalog validation Job 131754303790 and scheduling Job 131754268500 also passed.

The Windows trace proves CopyFileEx copied all four synthetic AppData files into a PID-specific staging sibling, then activated the portable `Minetest` profile. A second launch reused the profile and skipped merging AppData. Exact content/cache-tag assertions, AppData immutability, stale staging preservation, PID-stage cleanup, path-with-spaces and existing-profile/no-merge all passed.

**Current downloadable file:** the actual inner Windows ZIP from Artifact 14018204334 is 20,792,171 bytes, SHA-256 `36062ddb228fa9fec9bb864036012d4ac6a93e75c7e50f031b26a462baeebb39`; its 533-entry ZIP integrity check passed. Artifact wrapper SHA-256 is `88277ca613a04ffa255bedbc538229a260f32b94bc5bcb3558cc2402d45f8571`.

Next is real Windows 10 acceptance, not another engine phase: extract to a new empty directory (preferably a path with spaces, outside the existing installation), launch `bin/luanti.exe`, allow first-run migration without deleting or renaming `%APPDATA%/Minetest`, and verify the package-root `Minetest` folder. Check Content tab download, create a world, save settings, inspect logs/screenshots/texture/cache paths, confirm no new writes into AppData, and try a non-system/removable drive if practical. Ask for the observed outcome and any screenshot/log when the user finishes. Keep font/UI work deferred. Do not merge this branch into main.

## Handoff — mixed-script baseline and Arabic descender clipping

Starting HEAD before the fix: bc446c40f7d4f37625052fed7dec4cbdc21421a1. Work only on `work/arabic-engine-support`; protected main remains a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d.

The user confirmed Arabic appears in the Windows portable application, then reported that Arabic text sat lower than Latin/digits in the same line and that small labels, progress text and inventory elements were clipped at the bottom.

Source review found that the primary UI face is Arimo and Arabic glyphs are supplied by Noto Sans Arabic through the fallback chain. CGUITTFont used each glyph owner's own ascender when placing glyphs, creating two baselines in one shaped line. Its line height also measured only the primary face, ignoring the fallback's deeper descender.

The current atomic batch replaces per-face baselines with a shared maximum-ascender baseline, sizes the line box from the entire fallback chain, uses matching FreeType pixel-height metrics, adds an Arimo/Noto mixed-text raster-bound test and changes both CI test gates to 18.

Next steps:
1. Inspect the pushed HEAD and complete diff; verify all required Markdown files are in the same source commit.
2. Run the Arabic test-source validator and one full Linux/Windows CI.
3. Require configure/build success and TestArabicTextLayout 18/18 on both platforms, with package checks and uploads.
4. Ask the user to repeat the short-label, inventory, progress-bar and mixed-string GUI checks using the fresh Windows package.
5. If clipping remains in specific fixed-size controls, inspect the owner widget's sizing and clipping rectangle instead of adding arbitrary global offsets or padding.

## Handoff after Run #119 — shared baseline CI accepted

The source commit d2f2803d56943b5489837209d365a85308e99d7b passed [Run #119 / 43428203852](https://github.com/majd7772233-a11y/Mineclonia-Arabic/actions/runs/43428203852). Both Windows and Linux configured and built successfully. Both passed the Arabic regression gate at 18/18 and FileSys at 16/16; Windows additionally passed the portable migration smoke test and uploaded its package.

Windows Artifact 14039541061 (20,685,467 bytes, SHA-256 c8400dc4340a1390328a03eb93213f8fd22268b8ae00b11ee5567432bad5944e). Linux Artifact 14037439127 (22,739,780 bytes, SHA-256 546ff3ccd3a4e2bd65dece1e1793ef9412745f0e18d7ffb1451b55a16aa4dc4f).

Run #119 verifies first-launch migration, second startup, world discovery beneath the portable profile, spaces in package paths, AppData immutability, stale staging preservation and no-merge behavior when a portable profile already exists.

**Next exact task:** user-side visual acceptance of the fresh Windows ZIP. Inspect short labels, inventory text, loading/progress text and mixed Arabic/English/digit lines. Confirm the baseline is shared and no glyph bottoms are clipped. If an individual fixed-size widget still clips, trace its element height and clipping rectangle. Do not start general font restyling before these observations.


## 2026-12-30 — Publication docs and hygiene completed

Public documentation now has Arabic and English entry points: README.md and README.en.md. THIRD_PARTY_NOTICES.md records the mixed upstream licensing, and docs/RELEASE_READINESS.md records cleanup decisions and open release gates.

Repository hygiene:
- Root .gitignore excludes local build/cache/user-data outputs using scoped rules.
- Removed the empty luanti/5.17.0/.extracted marker.
- Removed generated luanti/5.17.0/minetest.conf (language = ar); this exact path is ignored.
- No source, translation catalog, binary, font, or license asset was removed.

Starting refs: work/arabic-engine-support at 0140bb03005fb94c313f06a5e5e156d28916f08f; main at a738a6bddbc0a75fc882ef68d3ffb3b00592aa0d (leave unchanged).

Last recorded engine CI remains Run #119 / 43428203852. It passed Windows and Linux builds, TestArabicTextLayout 18/18, TestFileSys 16/16, and package upload. This documentation/hygiene batch does not have a new CI run.

**Next actual work:** once the Windows device is online, inspect the local checkout and the ready-made Luanti Portable Test directory against this repository state. Then run the packaged client and record the visual acceptance cases in docs/RELEASE_READINESS.md. Do not claim full public-release readiness until GUI acceptance, runtime translation testing, and translation-license provenance are resolved.


## File map and licensing notice follow-up — 2026-12-30

docs/FILE_MAP.md now lists the new bilingual README and release-preparation files. THIRD_PARTY_NOTICES.md correctly distinguishes the engine source COPYING.LESSER notice from the media/attribution inventory in LICENSE.txt. This is documentation-only and does not change the prior Run #119 evidence or the remaining manual Windows acceptance steps.


## 2026-12-30 — Native Arabic client is the release product

Continue the integration on work/arabic-engine-support, then open a PR to main. The owner explicitly requested the final merge; main becomes the canonical branch after successful CI.

The old luanti/5.17.0 tree must be removed entirely. It was a legacy unmodified bundle and is no longer the engine source. Use only luanti/code. Remove ENABLE_ARABIC_LANGUAGE.ps1/.bat and their PowerShell test, remove the standalone MO bridge implementation, and remove the old translation-only v7 workflow. Do not change the user's installed D:\Programs\Luanti Portable Test folder or worlds.

The translation builder now needs to:
- Generate only the Mineclonia TR catalogs and native PO plural catalog.
- Record the owner's manual playtest on local release=39603 with the rebuilt Luanti 5.17.0 client in the manifest.
- Avoid saying the source snapshot is byte-identical to the local game; the source catalog commit remains 4ba113d1ce7afbc5b480b5b0e41b6c0037c8d8da.
- Never emit or install the old LANG_CODE MO bridge or activation scripts.

The combined workflow should build Windows and Linux, require Arabic 18/18 and FileSys 16/16 on both, generate the Mineclonia overlay, and publish one stable GitHub Release from main only. PR CI must pass before merge; the release job will then run on main push. Verify all uploaded assets and SHA-256 files before reporting success.

PO refinements in this batch: White Concrete Stairs -> درج خرساني أبيض; White Terracotta Stairs -> درج تيراكوتا أبيض; White Concrete Slab -> بلاطة خرسانية بيضاء; White Terracotta Slab -> بلاطة تيراكوتا بيضاء; Screwdriver -> مفك البراغي. The local installed catalogs already contained the corresponding keys. The ready-made Luanti package and user's worlds were inspected but left untouched.


## CI #122 correction — Lua validator path

Run #122 / 52698847155 passed the translation-package job, built the 163-module/5,018-entry Mineclonia translation ZIP, and passed Luanti builtin/gettext checks. The catalog-validation job failed because tools/validate_lua_syntax.py still listed the deleted luanti/5.17.0/builtin as a required root. No Lua parse error was reported.

The validator is corrected to inspect only luanti/code/builtin. Retain the Arabic language-entry comma assertion. A new PR run must pass catalog-validation before Windows and Linux build jobs can start.


## Handoff — public presentation and single PR CI path

The public README pair and project overview now present Mineclonia Arabic in the creator's first-person voice: the Arabic experience, engine-level shaping and BiDi, Noto Sans Arabic, translation scope, hands-on playtesting, and install steps. The release notes and PR #1 description use the same product-focused style. They do not recount historical cleanup decisions.

The engine workflow now runs branch validation through pull_request to main. Push-triggered build/release is limited to main, preventing duplicate full builds for the same feature-branch commit. The stable release job remains main-only and requires Linux, Windows and translation-package success.

Starting head at preparation: 3dbb6a36f1c2a63899f3759a860dff6781532277.
Runs #124 (push, previous trigger configuration) and #125 (PR) both passed catalog and translation-package jobs; Windows/Linux remained in vcpkg manifest installation when last checked. Do not merge until current PR check has completed successfully.

Prepared documentation to commit together: README.md, README.en.md, docs/PROJECT_OVERVIEW.md, docs/BUILD_TESTING.md, docs/PROJECT_STATE.md, docs/ARABIC_ENGINE_WORKLOG.md, docs/ARABIC_ENGINE_HANDOFF.md, and the updated engine workflow.


## Current handoff — Run #124 Linux verified; Windows dependency install pending

Run #124 / 52699417173 on 3dbb6a36f1c2a63899f3759a860dff6781532277:
- sanity, catalog validation, and translation-package jobs passed.
- Linux job 163095188338 passed configure/build, TestArabicTextLayout 18/18, TestFileSys 16/16, package checks, and artifact upload.
- Linux artifact 18220855636: SHA-256 85e3ddb45eef113b577df998c1ed0d063f1262baf313eadccc8a494e2004abbe. Inner TAR SHA-256 531af0911f4d1f066c55972ce55a1d73ccf29cb42428134cefbac36d0b173503.
- Translation artifact 18218977772 is verified; nested translation ZIP SHA-256 e16165ce4b08a19568fdc2ea4fd987f38e04d1de59b2ac41c6b3f2bb8d501b7e.

Windows job 163095188296 was still inside Install manifest dependencies. Do not claim it has reached CMake or test execution. Run #125 / 52699424645 also has Windows in vcpkg install and Linux in Build client.

Prepared but not yet pushed documentation commit: e126b8a4a966551793b3e1618370839e25958b91 (parent 3dbb6a36f1c2a63899f3759a860dff6781532277). It contains the polished Arabic/English README, project overview, release narrative, main-only push trigger, and updated build/testing docs.

Next sequence:
1. Wait until Run #124 Windows vcpkg install completes and its binary cache save step succeeds.
2. Update work/arabic-engine-support to commit e126b8a4a966551793b3e1618370839e25958b91 using expected_sha=3dbb6a36f1c2a63899f3759a860dff6781532277; push triggers only PR validation because the new workflow limits push to main.
3. Let the new PR run finish and require Windows+Linux+translation-package success.
4. Merge PR #1 into main with expected_head_sha for the tested commit.
5. Confirm main push run publishes stable release assets and SHA checksums.
6. Fast-forward the clean local checkout D:\MyApps\Mineclonia-Arabic to main; leave D:\Programs\Luanti Portable Test and user worlds untouched.
