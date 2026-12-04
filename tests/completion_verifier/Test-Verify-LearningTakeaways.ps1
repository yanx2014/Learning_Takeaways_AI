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
Assert-Equal $actualExit 10 'incomplete project process exit'
Assert-Equal $parsed.exit_code 10 'incomplete project report exit'
if (@($parsed.criteria | Where-Object Status -eq 'FAIL').Count -eq 0) { throw 'Incomplete project lacked failing criteria' }
Write-Output 'PASS: incomplete project report includes explicit failures'
