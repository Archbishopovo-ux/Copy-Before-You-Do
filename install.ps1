[CmdletBinding()]
param(
    [ValidateSet("trae-cn", "trae", "claude-code", "codex", "cursor")]
    [string]$Agent,

    [ValidateSet("global", "project")]
    [string]$Scope = "global",

    [string]$ProjectRoot = (Get-Location).Path,

    [string]$SkillsRoot
)

Set-StrictMode -Version Latest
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

if (-not $Agent -and -not $SkillsRoot) {
    throw "Specify -Agent (trae-cn, trae, claude-code, codex, or cursor) or provide -SkillsRoot for another host."
}

if (-not $HOME -and -not $SkillsRoot -and $Scope -eq "global") {
    throw "HOME is unavailable. Provide -SkillsRoot explicitly."
}

$projectRootFull = [System.IO.Path]::GetFullPath($ProjectRoot)

if ($SkillsRoot) {
    $skillsBase = [System.IO.Path]::GetFullPath($SkillsRoot)
    $hostLabel = if ($Agent) { $Agent } else { "custom" }
}
elseif ($Scope -eq "global") {
    $globalRoots = @{
        "trae-cn"    = Join-Path $HOME ".trae-cn/skills"
        "trae"       = Join-Path $HOME ".trae/skills"
        "claude-code" = Join-Path $HOME ".claude/skills"
        "codex"      = Join-Path $HOME ".agents/skills"
        "cursor"     = Join-Path $HOME ".cursor/skills"
    }
    $skillsBase = $globalRoots[$Agent]
    $hostLabel = $Agent
}
else {
    $projectRoots = @{
        "trae-cn"    = Join-Path $projectRootFull ".trae/skills"
        "trae"       = Join-Path $projectRootFull ".trae/skills"
        "claude-code" = Join-Path $projectRootFull ".claude/skills"
        "codex"      = Join-Path $projectRootFull ".agents/skills"
        "cursor"     = Join-Path $projectRootFull ".cursor/skills"
    }
    $skillsBase = $projectRoots[$Agent]
    $hostLabel = $Agent
}

$targetRoot = Join-Path $skillsBase $skillName

$missing = @()
foreach ($file in $files) {
    $source = Join-Path $sourceRoot $file
    if (-not (Test-Path -LiteralPath $source -PathType Leaf)) {
        $missing += $source
    }
}

if ($missing.Count -gt 0) {
    throw "Missing required package files:`n$($missing -join "`n")"
}

New-Item -ItemType Directory -Path $targetRoot -Force | Out-Null

foreach ($file in $files) {
    $source = Join-Path $sourceRoot $file
    $destination = Join-Path $targetRoot $file
    Copy-Item -LiteralPath $source -Destination $destination -Force
}

Write-Host "CBD installed for $hostLabel ($Scope): $targetRoot"
Write-Host "Copied $($files.Count) portable package files."
Write-Host "Verify that the host discovers the Skill, then run one real first-use adaptation."

if ($Agent -eq "trae-cn" -and $Scope -eq "global") {
    Write-Host "Do not install user Skills under ~/.trae-cn/builtin_skills/."
}
