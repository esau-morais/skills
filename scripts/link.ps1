# Windows: pull this repo and link its skills into ~\.agents\skills and ~\.claude\skills.
# Uses junctions, so it needs no admin rights. Skill folders of your own are left alone.
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
$source = Join-Path $repo 'skills'

git -C $repo pull --ff-only
if ($LASTEXITCODE) { throw 'git pull failed' }

foreach ($folder in "$HOME\.agents\skills", "$HOME\.claude\skills") {
    New-Item -ItemType Directory -Force $folder | Out-Null

    foreach ($item in Get-ChildItem $folder -Directory | Where-Object LinkType -eq 'Junction') {
        $target = [string]($item.Target | Select-Object -First 1)
        if ($target.StartsWith("$source\") -and -not (Test-Path $target)) {
            [IO.Directory]::Delete($item.FullName)
            "removed $($item.FullName)"
        }
    }

    foreach ($skill in Get-ChildItem $source -Directory) {
        $path = Join-Path $folder $skill.Name
        $existing = Get-Item $path -Force -ErrorAction SilentlyContinue
        if (-not $existing) {
            New-Item -ItemType Junction -Path $path -Target $skill.FullName | Out-Null
            "linked $path"
        } elseif ([string]($existing.Target | Select-Object -First 1) -ne $skill.FullName) {
            "kept your own $path"
        }
    }
}
