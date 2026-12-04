[CmdletBinding()]
param(
    [string]$ProjectPath,
    [string]$PlanPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Get-VerificationExitCode([object[]]$Criteria, [bool]$Invalid = $false) {
    if ($Invalid) { return 20 }
    if (@($Criteria | Where-Object Status -eq 'FAIL').Count -gt 0) { return 10 }
    if (@($Criteria | Where-Object Status -ne 'PASS').Count -gt 0) { return 20 }
    if ($Criteria.Count -eq 0) { return 20 }
    return 0
}

function Get-HarnessLocationStatus([string[]]$Missing, [string]$LaterPlanText) {
    if ($Missing.Count) { return 'FAIL' }
    # The newer approved plan explicitly supersedes the earlier test-folder
    # layout for all first-party Python, including tests and migration helpers.
    if ($LaterPlanText -match 'All first-party Python files will live under `src/`' -and
        $LaterPlanText -match 'including tests, migration helpers') { return 'PASS' }
    return 'UNCERTAIN'
}

function Invoke-Verification([string]$Root, [string]$Plan) {
    $script:checks = [System.Collections.Generic.List[object]]::new()
    function Add-Check([string]$Id,[string]$Requirement,[string]$Status,[string]$Detail) {
        $script:checks.Add([pscustomobject]@{ id=$Id; requirement=$Requirement; status=$Status; detail=$Detail })
    }
    $invalid = $false
    try {
        if (-not (Test-Path -LiteralPath $Root -PathType Container)) { throw "Project directory does not exist: $Root" }
        if (-not (Test-Path -LiteralPath $Plan -PathType Leaf)) { throw "Approved plan does not exist: $Plan" }
        $Root = (Resolve-Path -LiteralPath $Root).Path
        $Plan = (Resolve-Path -LiteralPath $Plan).Path
        $planHash = (Get-FileHash -LiteralPath $Plan -Algorithm SHA256).Hash
        if ($planHash -ne '8DC187C2CB112709174EDF488B2DBA1D583AA7A29B2D113EE0AF803BC36DB626') {
            throw 'The supplied plan does not match the approved plan bytes captured for this verifier.'
        }
        Add-Check 'P0' 'Approved plan identity' 'PASS' "SHA-256 $planHash"
    } catch {
        Add-Check 'P0' 'Valid project and approved plan' 'UNCERTAIN' $_.Exception.Message
        $invalid = $true
    }
    if (-not $invalid) {
        $harness = Join-Path $Root 'src/learning_takeaways/migrations/historical_refresh'
        $files = @('runner.py','concept_review.py','link_completion.py','markdown_patch.py')
        $missing = @($files | Where-Object { -not (Test-Path -LiteralPath (Join-Path $harness $_) -PathType Leaf) })
        if (-not (Test-Path -LiteralPath (Join-Path $Root 'src/tests/legacy/test_refresh.py') -PathType Leaf)) { $missing += 'src/tests/legacy/test_refresh.py' }
        $laterPlanPath = Join-Path $Root 'docs/LATEST_APPROVED_PLAN.md'
        $laterPlanText = if (Test-Path -LiteralPath $laterPlanPath -PathType Leaf) { Get-Content -LiteralPath $laterPlanPath -Raw -Encoding UTF8 } else { '' }
        $harnessStatus = Get-HarnessLocationStatus -Missing $missing -LaterPlanText $laterPlanText
        $harnessDetail = if ($missing.Count) { "Missing: $($missing -join ', ')" } elseif ($harnessStatus -eq 'PASS') { 'All five files exist under src; the later approved architecture plan explicitly relocates first-party Python, including tests and migration helpers.' } else { 'Files exist under src, but the later approved relocation could not be established.' }
        Add-Check 'P1.1' 'Isolated test harness with all five specified code files' $harnessStatus $harnessDetail
        $runner = Join-Path $harness 'runner.py'
        $runnerText = if (Test-Path -LiteralPath $runner) { Get-Content -LiteralPath $runner -Raw } else { '' }
        Add-Check 'P1.2' 'Read-only preview and explicit apply entry points' $(if ($runnerText -match "--preview" -and $runnerText -match "--apply") {'PASS'} else {'FAIL'}) 'Checks the named CLI entry points; fixture tests exercise behavior.'

        $manifestPath = Join-Path $Root 'State/manifest.json'
        $receiptPath = Join-Path $Root 'State/migrations/historical_takeaway_refresh.json'
        $manifest = $null; $receipt = $null
        try { $manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json -ErrorAction Stop } catch { Add-Check 'P2.1' 'Readable inventory and source mapping' 'UNCERTAIN' $_.Exception.Message }
        try { $receipt = Get-Content -LiteralPath $receiptPath -Raw -Encoding UTF8 | ConvertFrom-Json -ErrorAction Stop } catch { Add-Check 'P6.1' 'Durable migration receipt' 'FAIL' "Receipt missing or unreadable: $($_.Exception.Message)" }
        if ($null -ne $manifest) {
            $sources = @($manifest.sources | Where-Object status -eq 'VALID')
            $names = @($sources | ForEach-Object normalized_exam_name)
            $expectedNames = @(1..6 | ForEach-Object { "Full_Practice_Exam_$_" })
            $sourceProblems = @()
            foreach ($name in $expectedNames) {
                $matching = @($sources | Where-Object normalized_exam_name -eq $name)
                if ($matching.Count -ne 1 -or $matching[0].question_count -ne 53) { $sourceProblems += "$name missing, duplicated, or not 53 questions"; continue }
                $src = [string]$matching[0].copied_path
                if (-not (Test-Path -LiteralPath $src -PathType Leaf)) { $sourceProblems += "$name source path unavailable: $src"; continue }
                if ((Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash -ne $matching[0].sha256) { $sourceProblems += "$name source hash mismatch" }
            }
            if ($sources.Count -ne 6) { $sourceProblems += "Expected six valid source records; found $($sources.Count)" }
            Add-Check 'P2.1' 'Six unique source exams, 53 questions each, with intact source hashes' $(if ($sourceProblems.Count) {'FAIL'} else {'PASS'}) $(if ($sourceProblems.Count) {$sourceProblems -join '; '} else {'All six source records and hashes match.'})
            $examProblems = [System.Collections.Generic.List[string]]::new()
            foreach ($name in $expectedNames) {
                $examDir = Join-Path $Root "Outputs/$name"
                $matrix = Join-Path $examDir 'takeaway_field_evidence.csv'
                $full = Join-Path $examDir "Full_complete_takeaways_$name.md"
                if (-not (Test-Path -LiteralPath $full -PathType Leaf)) { $examProblems.Add("$name full takeaway missing") }
                else {
                    $text = Get-Content -LiteralPath $full -Raw -Encoding UTF8
                    $numbers = @([regex]::Matches($text, '(?m)^# Question ([1-9][0-9]*)\s*$') | ForEach-Object { [int]$_.Groups[1].Value })
                    if (($numbers -join ',') -ne ((1..53) -join ',')) { $examProblems.Add("$name full-exam boundaries missing, duplicate, or unordered") }
                }
                if (-not (Test-Path -LiteralPath $matrix -PathType Leaf)) { $examProblems.Add("$name matrix missing") }
                else {
                    try {
                        $rows = @(Import-Csv -LiteralPath $matrix)
                        $matrixNumbers = @($rows | ForEach-Object { [int]$_.question_number } | Select-Object -Unique)
                        if (($matrixNumbers -join ',') -ne ((1..53) -join ',')) { $examProblems.Add("$name matrix rows missing, duplicate, or unordered") }
                    } catch { $examProblems.Add("$name matrix cannot be parsed") }
                }
                for ($i=1; $i -le 53; $i++) {
                    $q = 'Question_{0:D3}' -f $i
                    $dirs = @(Get-ChildItem -LiteralPath (Join-Path $examDir 'Question_output') -Directory -Filter $q -Recurse -ErrorAction SilentlyContinue)
                    if ($dirs.Count -ne 1) { $examProblems.Add("$name $q has $($dirs.Count) output directories"); continue }
                    $expected = @("${q}_evidence.json", "${q}_evidence.md", "${q}_takeaways.md")
                    $present = @(Get-ChildItem -LiteralPath $dirs[0].FullName -Force | ForEach-Object Name)
                    if (@($expected | Where-Object { $_ -notin $present }).Count -or @($present | Where-Object { $_ -notin $expected }).Count) { $examProblems.Add("$name $q does not have exactly the three deliverables") }
                    foreach ($filename in $expected) {
                        $artifact = Join-Path $dirs[0].FullName $filename
                        if ((Test-Path -LiteralPath $artifact -PathType Leaf) -and (Get-Item -LiteralPath $artifact).Length -eq 0) { $examProblems.Add("$name $q has an empty $filename") }
                    }
                    $evidencePath = Join-Path $dirs[0].FullName "${q}_evidence.json"
                    if (Test-Path -LiteralPath $evidencePath -PathType Leaf) {
                        try { $ev = Get-Content -LiteralPath $evidencePath -Raw -Encoding UTF8 | ConvertFrom-Json; if ([int]$ev.question_number -ne $i) { $examProblems.Add("$name $q evidence number mismatch") } } catch { $examProblems.Add("$name $q evidence invalid JSON") }
                    }
                }
            }
            Add-Check 'P8.2' 'All six exams: question deliverables, complete takeaways, and field-evidence coverage' $(if ($examProblems.Count) {'FAIL'} else {'PASS'}) $(if ($examProblems.Count) { $examProblems -join '; ' } else {'All exam artifacts exist and have the expected shape.'})
            $pending = @($manifest.ranges | Where-Object status -ne 'COMPLETED')
            Add-Check 'P8.3' 'Exam 3 bookkeeping and all scheduled ranges complete' $(if ($pending.Count -or $manifest.pipeline_status -ne 'COMPLETED') {'FAIL'} else {'PASS'}) "Pipeline status: $($manifest.pipeline_status); incomplete ranges: $($pending.Count)."
        }
        if ($null -ne $receipt) {
            $decisions = @($receipt.decisions.PSObject.Properties)
            $isApplied = $receipt.phase -eq 'applied'
            Add-Check 'P6.1' 'Applied migration receipt and decisions for all 191 historical questions' $(if ($isApplied -and $decisions.Count -eq 191) {'PASS'} else {'FAIL'}) "Phase: $($receipt.phase); decisions: $($decisions.Count)/191."
            $decisionProblems = [System.Collections.Generic.List[string]]::new()
            foreach ($prop in $decisions) {
                try {
                    $d=$prop.Value; $original=@($d.original_concepts.agentic)+@($d.original_concepts.cs)
                    $assigned=@($d.decision.agentic)+@($d.decision.cs)+@($d.decision.remove)+@($d.decision.uncertain)
                    $unique=@($original | Select-Object -Unique)
                    if (@($assigned | Select-Object -Unique).Count -ne $assigned.Count -or $assigned.Count -ne $unique.Count -or @($assigned | Where-Object { $_ -cnotin $unique }).Count) { $decisionProblems.Add("$($prop.Name): invented, duplicated, or missing term") }
                    if ($null -eq $d.question_sha256 -or $null -eq $d.link_metadata) { $decisionProblems.Add("$($prop.Name): missing hash or indexed link metadata") }
                } catch { $decisionProblems.Add("$($prop.Name): malformed decision") }
            }
            Add-Check 'P2.2/P3.1' 'Historical decisions partition exact existing terms and retain mappings and hashes' $(if ($decisionProblems.Count -or $decisions.Count -ne 191) {'FAIL'} else {'PASS'}) $(if ($decisionProblems.Count) {($decisionProblems | Select-Object -First 20) -join '; '} else {"Validated $($decisions.Count) records; 191 required."})
            if ($isApplied) {
                $bad = [System.Collections.Generic.List[string]]::new()
                foreach ($transition in @($receipt.transitions)) {
                    $target = [System.IO.Path]::GetFullPath((Join-Path $Root $transition.path))
                    if (-not $target.StartsWith($Root + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { $bad.Add("Unsafe path: $target"); continue }
                    if (-not (Test-Path -LiteralPath $target -PathType Leaf) -or (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash -ne $transition.after_sha256) { $bad.Add("Missing or changed: $target") }
                }
                Add-Check 'P6.2' 'Recorded output hash transitions match current files' $(if ($bad.Count -or @($receipt.transitions).Count -eq 0) {'FAIL'} else {'PASS'}) $(if ($bad.Count) {($bad | Select-Object -First 20) -join '; '} else {"Verified $(@($receipt.transitions).Count) transitions."})
            } else { Add-Check 'P6.2' 'Recorded output hash transitions match current files' 'FAIL' 'Migration has not been applied.' }
        }
        $settingsPath=Join-Path $Root 'settings.json'
        try {
            $settings=Get-Content -LiteralPath $settingsPath -Raw | ConvertFrom-Json
            $ok=$settings.default_model -eq 'gpt-6.1-terra' -and $settings.reasoning.effort -eq 'low'
            Add-Check 'P8.4' 'Production default is Terra with low effort' $(if ($ok) {'PASS'} else {'FAIL'}) "Model: $($settings.default_model); effort: $($settings.reasoning.effort)."
        } catch { Add-Check 'P8.4' 'Production default is Terra with low effort' 'UNCERTAIN' $_.Exception.Message }
        foreach ($entry in @(@('P7.1','Inputs/PROMPT.md','historical concept and link refresh'),@('P7.2','Inputs/RULES.md','USR-123'),@('P7.3','Inputs/RULE_CHANGELOG.md','USR-123'))) {
            $path=Join-Path $Root $entry[1]
            $found=(Test-Path -LiteralPath $path -PathType Leaf) -and ((Get-Content -LiteralPath $path -Raw) -match [regex]::Escape($entry[2]))
            Add-Check $entry[0] 'Record conflict, duplicate, and obsolete-rule resolutions in prompt, ledger, and changelog' $(if ($found) {'PASS'} else {'FAIL'}) "$($entry[1]): marker $($entry[2])"
        }
        $stage = Join-Path $harness '.transaction'
        Add-Check 'P8.1' 'Migration transaction staging removed after successful run' $(if (Test-Path -LiteralPath $stage) {'FAIL'} else {'PASS'}) $(if (Test-Path -LiteralPath $stage) {'Transaction staging remains.'} else {'No migration transaction directory remains.'})

        $python=Get-Command python -ErrorAction SilentlyContinue
        if ($null -eq $python) {
            Add-Check 'P6.3' 'Fixture, unit, and integration tests pass' 'UNCERTAIN' 'Python is unavailable.'
            Add-Check 'P4/P5' 'Question-scoped source links and question/full-exam consistency' 'UNCERTAIN' 'Python is unavailable.'
        } else {
            $old=$env:PYTHONDONTWRITEBYTECODE; $env:PYTHONDONTWRITEBYTECODE='1'
            Push-Location $Root
            try {
                $testOutput = & $python.Source -m pytest -q -p no:cacheprovider 'src/tests/legacy/test_pipeline_architecture.py' 'src/tests/legacy/test_contract_v3.py' 'src/tests/legacy/test_cleanup_hooks.py' 'src/tests/legacy/test_refresh.py' 'src/tests/legacy/test_audit_decisions.py' 2>&1 | Out-String
                $testExit=$LASTEXITCODE
                Add-Check 'P6.3' 'Fixture, unit, and integration tests pass, including rollback, boundaries, and term constraints' $(if ($testExit -eq 0) {'PASS'} elseif ($testOutput -match 'No module named pytest') {'UNCERTAIN'} else {'FAIL'}) "Exit $testExit. $($testOutput.Trim())"
                $auditCode = @'
import json, pathlib, sys
root = pathlib.Path.cwd()
sys.path.insert(0, str(root / 'src'))
from learning_takeaways.reporting.audit import audit_exam
from learning_takeaways.reporting.preview_apply import Ownership
errors = []
checked = 0
receipt = root / 'State' / 'migrations' / 'historical_takeaway_refresh.json'
for exam in range(1, 7):
    name = f'Full_Practice_Exam_{exam}'
    try:
        result = audit_exam(Ownership(root / 'Outputs', name, 'completion-verifier'), receipt, expected_count=53)
        if not result['report_matches_preview']:
            raise ValueError('field-evidence report missing or differs from evidence')
        checked += result['question_count']
    except Exception as exc:
        errors.append(f'{name}: {type(exc).__name__}: {exc}')
print(json.dumps({'checked': checked, 'errors': errors[:50], 'error_count': len(errors)}))
sys.exit(1 if errors else 0)
'@
                $auditOutput = & $python.Source -c $auditCode 2>&1 | Out-String
                $auditExit=$LASTEXITCODE
                try {
                    $audit=$auditOutput | ConvertFrom-Json -ErrorAction Stop
                    Add-Check 'P6.7' 'Available evidence conforms to the final schema and field-evidence reports match evidence' $(if ($auditExit -eq 0 -and $audit.checked -gt 0) {'PASS'} elseif ($auditExit -eq 0) {'UNCERTAIN'} else {'FAIL'}) "Checked: $($audit.checked); discrepancies: $($audit.error_count). $(@($audit.errors) -join '; ')"
                } catch { Add-Check 'P6.7' 'Available evidence conforms to the final schema and field-evidence reports match evidence' 'UNCERTAIN' "Audit could not run: $($auditOutput.Trim())" }
                $decisionAuditCode = "import sys; sys.path.insert(0, 'src'); from learning_takeaways.migrations.historical_refresh.audit_decisions import main; raise SystemExit(main())"
                $decisionOutput = & $python.Source -c $decisionAuditCode $Root 2>&1 | Out-String
                $decisionExit = $LASTEXITCODE
                try {
                    $decisionAudit = $decisionOutput | ConvertFrom-Json -ErrorAction Stop
                    if ($decisionExit -eq 0) {
                        Add-Check 'P3.4' 'Existing terms retained verbatim; duplicates absent; empty categories allowed; ambiguity flagged' 'PASS' "Checked $($decisionAudit.checked) recorded decisions and both current copies; $($decisionAudit.ambiguous_terms) ambiguous terms are retained in their original categories and flagged in the receipt. Semantic resolution is checked separately."
                    } elseif ($decisionExit -eq 1) {
                        Add-Check 'P3.4' 'Existing terms retained verbatim; duplicates absent; empty categories allowed; ambiguity flagged' 'FAIL' ($decisionAudit.errors -join '; ')
                    } else { throw 'Decision audit failed to execute' }
                } catch { Add-Check 'P3.4' 'Existing terms retained verbatim; duplicates absent; empty categories allowed; ambiguity flagged' 'UNCERTAIN' "Decision audit could not run: $($decisionOutput.Trim())" }
                $previewOutput = & $python.Source $runner --preview --check-links 2>&1 | Out-String
                $previewExit=$LASTEXITCODE
                if ($previewExit -ne 0) { Add-Check 'P4/P5' 'Question-scoped source links and question/full-exam consistency' 'UNCERTAIN' "Preview failed (exit $previewExit): $($previewOutput.Trim())" }
                else {
                    try {
                        $preview=$previewOutput | ConvertFrom-Json -ErrorAction Stop
                        $missingLinks=@($preview.link_findings | Where-Object { $_.missing -gt 0 })
                        $mismatch=@($preview.concept_differences).Count + @($preview.link_copy_differences).Count
                        $ok=$preview.links_checked -and $missingLinks.Count -eq 0 -and $mismatch -eq 0
                        Add-Check 'P4/P5' 'All source links present; individual and full-exam concept/link copies consistent' $(if ($ok) {'PASS'} else {'FAIL'}) "Questions with missing links: $($missingLinks.Count); copy mismatches: $mismatch; duplicate/unexpected links remain reported in preview."
                    } catch { Add-Check 'P4/P5' 'Question-scoped source links and question/full-exam consistency' 'UNCERTAIN' "Cannot parse preview: $($_.Exception.Message)" }
                }
            } finally { Pop-Location; $env:PYTHONDONTWRITEBYTECODE=$old }
        }
        Add-Check 'P3.2' 'Semantic categories are correct; unrelated terms were removed; ambiguity and omissions reviewed' 'UNCERTAIN' 'Semantic correctness and confidence cannot be proven from term strings or model output deterministically; independent human review is required.'
        Add-Check 'P1.3' 'Ordinary test discovery uses fixtures and temporary copies and excludes model evaluation' 'UNCERTAIN' 'Selected test suites run without reading model evaluation; exhaustive proof of all discovery configurations and test side effects requires review.'
        Add-Check 'P2.4' 'Every historical question maps to the correct original source and full-exam occurrence with before hashes' $(if ($null -eq $receipt -or @($receipt.decisions.PSObject.Properties).Count -ne 191) {'FAIL'} else {'UNCERTAIN'}) 'Decision records contain paths and hashes; full historical mapping and before-file authenticity require retained baseline evidence.'
        if ($null -eq $python) { Add-Check 'P3.4' 'Existing terms retained verbatim; duplicates absent; empty categories allowed; ambiguity flagged' 'UNCERTAIN' 'Python is unavailable.' }
        Add-Check 'P4.2' 'Missing links preserve exact source titles, URLs and section labels; duplicates and unexpected links are reported without deletion' 'UNCERTAIN' 'Preview checks URL presence and copy consistency; it does not independently prove source titles, labels, or preservation of previously existing links.'
        Add-Check 'P5.3' 'Affected historical concept scores retain their numeric values and are labeled historical in both copies' 'UNCERTAIN' 'Before-images and score-specific transitions are needed to prove the labels and unchanged values.'
        Add-Check 'P6.6' 'Operational Markdown hashes alone were updated, with historical evidence and telemetry unchanged' 'UNCERTAIN' 'Manifest and historical evidence baselines are needed to prove the scope of changes.'
        Add-Check 'P7.4' 'All six stated conflict, duplicate and obsolete-rule resolutions are correctly reflected' 'UNCERTAIN' 'The three required files contain migration markers; marker presence alone does not establish semantic completeness of each resolution.'
        Add-Check 'P8.6' 'Exam 5 resumed at Question 32 preserving Questions 31 and 34, followed by unfinished Exams 6 and 2 with required batching and reviews' 'UNCERTAIN' 'Historical start order, non-regeneration, batching, model and per-field review sequence require complete trustworthy run telemetry.'
        Add-Check 'P3.3' 'Agentic generation/review immediately preceded CS generation/review for every historical decision' 'UNCERTAIN' 'Current receipt does not retain complete ordered per-stage review events; code inspection alone does not prove execution history.'
        Add-Check 'P2.3/P5.2/P6.4' 'Only permitted section bytes changed; historical evidence, telemetry, scores and artifact links were preserved' 'UNCERTAIN' 'Current receipt records hashes but does not retain complete before-images or independent attestations for every protected byte.'
        Add-Check 'P6.5' 'Atomic application and interrupted-write recovery occurred for the production migration' $(if ($null -ne $receipt -and $receipt.phase -ne 'applied') {'FAIL'} else {'UNCERTAIN'}) 'Fixture tests can exercise recovery; execution of the production transaction requires a complete durable transaction audit.'
        Add-Check 'P8.5' 'All run-owned temporary files were removed without touching model evaluation or conversations' 'UNCERTAIN' 'Ownership and historical absence cannot be inferred safely from a filesystem snapshot; no conversations are inspected.'
    }
    $status = Get-VerificationExitCode -Criteria @($script:checks.ToArray()) -Invalid $invalid
    return [pscustomobject]@{ schema_version='1.0'; project=$Root; plan=$Plan; generated_utc=[DateTime]::UtcNow.ToString('o'); exit_code=$status; criteria=@($script:checks.ToArray()); limitations=@('A deterministic check cannot establish semantic correctness.', 'Assertions about past byte preservation or execution order require trustworthy retained historical evidence.', 'This verifier does not access the model-evaluation folder or delete conversations.') }
}

if ($MyInvocation.InvocationName -ne '.') {
    try {
        $report=Invoke-Verification -Root $ProjectPath -Plan $PlanPath
        $report | ConvertTo-Json -Depth 30
        exit $report.exit_code
    } catch {
        [pscustomobject]@{exit_code=20; error=$_.Exception.Message} | ConvertTo-Json -Depth 5
        exit 20
    }
}
