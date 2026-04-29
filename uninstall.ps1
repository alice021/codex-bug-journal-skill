param(
  [string]$Target = ""
)

$ErrorActionPreference = "Stop"

$argsList = @()
if ($Target -ne "") {
  $argsList += "--target"
  $argsList += $Target
}

python "$PSScriptRoot\uninstall.py" @argsList
