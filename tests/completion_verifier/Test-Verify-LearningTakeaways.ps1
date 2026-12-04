param([Parameter(Mandatory=$true)][string]$Verifier,
      [Parameter(Mandatory=$true)][string]$ProjectPath,
      [Parameter(Mandatory=$true)][string]$PlanPath)
$ErrorActionPreference='Stop'
. $Verifier -ProjectPath $ProjectPath -PlanPath $PlanPath
function Assert-Equal($Actual,$Expected,[string]$Label) {
    if ($Actual -ne $Expected) { throw "$Label expected $Expected, got $Actual" }
    Write-Output "PASS: $Label ($Actual)"
}
# Exercise result aggregation on a fully passing set, a failing set, and an
# uncertain set. This is a synthetic complete-criteria test, not a claim that
# a completed real exam project is available.
Assert-Equal (Get-VerificationExitCode -Criteria @([pscustomobject]@{Status='PASS'},[pscustomobject]@{Status='PASS'})) 0 'complete criteria'
Assert-Equal (Get-VerificationExitCode -Criteria @([pscustomobject]@{Status='PASS'},[pscustomobject]@{Status='FAIL'},[pscustomobject]@{Status='UNCERTAIN'})) 10 'incomplete criteria take precedence'
Assert-Equal (Get-VerificationExitCode -Criteria @([pscustomobject]@{Status='PASS'},[pscustomobject]@{Status='UNCERTAIN'})) 20 'uncertain criteria'
Assert-Equal (Get-VerificationExitCode -Criteria @() -Invalid $true) 20 'invalid invocation status'
Assert-Equal (Get-HarnessLocationStatus -Missing @() -LaterPlanText 'All first-party Python files will live under `src/`, including tests, migration helpers') 'PASS' 'later approved harness relocation'
Assert-Equal (Get-HarnessLocationStatus -Missing @() -LaterPlanText '') 'UNCERTAIN' 'unproven relocation stays uncertain'
Assert-Equal (Get-HarnessLocationStatus -Missing @('runner.py') -LaterPlanText 'All first-party Python files will live under `src/`, including tests, migration helpers') 'FAIL' 'relocation does not excuse missing harness'
$invalidReport = & pwsh -NoProfile -File $Verifier -ProjectPath (Join-Path $ProjectPath '__missing_project__') -PlanPath $PlanPath | Out-String
$invalidExit=$LASTEXITCODE
Assert-Equal $invalidExit 20 'invalid project process exit'
Assert-Equal (($invalidReport | ConvertFrom-Json).exit_code) 20 'invalid project report exit'
$missingReport = & pwsh -NoProfile -File $Verifier | Out-String
Assert-Equal $LASTEXITCODE 20 'missing parameters process exit'
Assert-Equal (($missingReport | ConvertFrom-Json).exit_code) 20 'missing parameters report exit'
$actualReport = & pwsh -NoProfile -File $Verifier -ProjectPath $ProjectPath -PlanPath $PlanPath | Out-String
$actualExit=$LASTEXITCODE
$parsed=$actualReport | ConvertFrom-Json
Assert-Equal $actualExit $parsed.exit_code 'actual project report matches process exit'
$expectedActual = Get-VerificationExitCode -Criteria @($parsed.criteria)
Assert-Equal $actualExit $expectedActual 'actual project criteria determine exit'
Write-Output 'PASS: actual project status reflects its verified criteria'
