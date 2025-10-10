param(
    [int]$Size
)

function Get-SizeFromUser {
    while ($true) {
        $input = Read-Host "Sisesta matriksi suurus (3-10)"
        if ([int]::TryParse($input, [ref]$null)) {
            $n = [int]$input
            if ($n -ge 3 -and $n -le 10) { return $n }
        }
        
    }
}

if (-not $Size) {
    $Size = Get-SizeFromUser
} else {
    if ($Size -lt 3 -or $Size -gt 10) {
        
        exit 1
    }
}


$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$outPath = Join-Path -Path $scriptDir -ChildPath 'output.txt'
if (Test-Path $outPath) { Remove-Item -Path $outPath -Force }

$rand = New-Object System.Random
for ($r = 0; $r -lt $Size; $r++) {
    $row = @()
    for ($c = 0; $c -lt $Size; $c++) {
        $num = $rand.Next(1,100) 
        if ($num -lt 10) { $row += "0$($num)" } else { $row += "$num" }
    }
    $line = $row -join " "
 
    Write-Host $line
  
    Add-Content -Path $outPath -Value $line
}
