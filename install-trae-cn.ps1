param(
    [ValidateSet("global", "project")]
    [string]$Scope = "global"
)

$ErrorActionPreference = "Stop"

$skillName = "copy-before-you-do"
$sourceRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$files = @(
    "SKILL.md",
    "CBD-FRIENDS.md",
    "CBD-AUTOMATIONS.md",
    "host-adaptation-template.md",
    "global-local-profile-template.md",
    "project-local-profile-template.md",
    "reference-map-template.md",
    "method-breakdown-template.md",
    "contract-template.md"
)

if ($Scope -eq "global") {
    $targetRoot = Join-Path $HOME ".trae-cn\skills\$skillName"
}
else {
    $targetRoot = Join-Path (Get-Location) ".trae\skills\$skillName"
}

New-Item -ItemType Directory -Path $targetRoot -Force | Out-Null

foreach ($file in $files) {
    $source = Join-Path $sourceRoot $file
    if (-not (Test-Path $source)) {
        throw "Missing required package file: $source"
    }

    Copy-Item -Path $source -Destination (Join-Path $targetRoot $file) -Force
}

Write-Host "CBD installed for Trae CN ($Scope): $targetRoot"
Write-Host "Restart Trae CN, then verify the skill appears in the Skills or / menu."
Write-Host "Do not install user skills under ~/.trae-cn/builtin_skills/."