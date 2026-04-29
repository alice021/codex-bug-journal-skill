param(
  [string]$Target = "",
  [string]$Project = "",
  [switch]$WithAgents,
  [switch]$OverwriteAgents
)

$ErrorActionPreference = "Stop"

$argsList = @()
if ($Target -ne "") {
  $argsList += "--target"
  $argsList += $Target
}
if ($Project -ne "") {
  $argsList += "--project"
  $argsList += $Project
}
if ($WithAgents) {
  $argsList += "--with-agents"
}
if ($OverwriteAgents) {
  $argsList += "--overwrite-agents"
}

python "$PSScriptRoot\install.py" @argsList
