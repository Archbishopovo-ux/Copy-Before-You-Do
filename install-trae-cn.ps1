param(
    [ValidateSet("global", "project")]
    [string]$Scope = "global"
)

$ErrorActionPreference = "Stop"

$installer = Join-Path $PSScriptRoot "install.ps1"
if (-not (Test-Path -LiteralPath $installer -PathType Leaf)) {
    throw "Missing generic installer: $installer"
}

& $installer -Agent "trae-cn" -Scope $Scope
