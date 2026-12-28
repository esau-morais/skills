# Windows: pull this repo, cloned at ~\.agents, and link its skills into ~\.claude\skills.
# Uses junctions, so it needs no admin rights. Skills of your own are left alone.
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
$source = Join-Path $repo 'skills'
$claude = "$HOME\.claude\skills"

git -C $repo pull --ff-only origin main
if ($LASTEXITCODE) { throw 'git pull failed' }
New-Item -ItemType Directory -Force $claude | Out-Null

foreach ($item in Get-ChildItem $claude -Directory | Where-Object LinkType -eq 'Junction') {
    $target = [string]($item.Target | Select-Object -First 1)
    if ($target.StartsWith("$source\") -and -not (Test-Path $target)) {
        [IO.Directory]::Delete($item.FullName)
        "removed $($item.Name)"
    }
}

foreach ($skill in Get-ChildItem $source -Directory) {
    $path = Join-Path $claude $skill.Name
    $existing = Get-Item $path -Force -ErrorAction SilentlyContinue
    if (-not $existing) {
        New-Item -ItemType Junction -Path $path -Target $skill.FullName | Out-Null
        "linked $($skill.Name)"
    } elseif ([string]($existing.Target | Select-Object -First 1) -ne $skill.FullName) {
        "kept your own $($skill.Name)"
    }
}
