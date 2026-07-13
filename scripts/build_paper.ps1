$ErrorActionPreference = "Stop"

$root = Split-Path -Parent $PSScriptRoot
$manuscript = Join-Path $root "paper\manuscript.md"
$stylesheet = Join-Path $root "paper\style.css"
$pdf = Join-Path $root "paper\amorce-505.pdf"
$html = Join-Path $root "paper\.amorce-505-build.html"
$browserProfile = Join-Path $env:TEMP "amorce-505-edge-profile-$PID"

$browsers = @(
    "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    "C:\Program Files\Google\Chrome\Application\chrome.exe",
    "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"
)
$browser = $browsers | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $browser) {
    throw "Edge or Chrome is required to produce the PDF."
}

try {
    & pandoc $manuscript `
        --from markdown `
        --to html5 `
        --standalone `
        --embed-resources `
        --mathml `
        --css $stylesheet `
        --output $html
    if ($LASTEXITCODE -ne 0) {
        throw "Pandoc failed with exit code $LASTEXITCODE."
    }

    $uri = [System.Uri]::new($html).AbsoluteUri
    if (Test-Path -LiteralPath $pdf) {
        Remove-Item -LiteralPath $pdf
    }
    & $browser `
        --headless `
        --disable-gpu `
        --user-data-dir=$browserProfile `
        --run-all-compositor-stages-before-draw `
        --virtual-time-budget=1500 `
        --no-pdf-header-footer `
        --print-to-pdf=$pdf `
        $uri
    for ($attempt = 0; $attempt -lt 150 -and -not (Test-Path -LiteralPath $pdf); $attempt++) {
        Start-Sleep -Milliseconds 100
    }
    # Edge peut retourner un code non nul après avoir correctement écrit le
    # fichier (messages de services d'arrière-plan). Le PDF produit fait foi.
    if (-not (Test-Path -LiteralPath $pdf) -or (Get-Item -LiteralPath $pdf).Length -eq 0) {
        throw "PDF generation failed."
    }

    $size = (Get-Item -LiteralPath $pdf).Length
    Write-Output "PDF generated: $pdf ($size bytes)"
}
finally {
    if (Test-Path -LiteralPath $html) {
        Remove-Item -LiteralPath $html
    }
    if (Test-Path -LiteralPath $browserProfile) {
        $resolvedProfile = [System.IO.Path]::GetFullPath($browserProfile)
        $resolvedTemp = [System.IO.Path]::GetFullPath($env:TEMP)
        if ($resolvedProfile.StartsWith($resolvedTemp, [System.StringComparison]::OrdinalIgnoreCase)) {
            for ($attempt = 0; $attempt -lt 30; $attempt++) {
                try {
                    Remove-Item -LiteralPath $browserProfile -Recurse -Force -ErrorAction Stop
                    break
                }
                catch {
                    Start-Sleep -Milliseconds 200
                }
            }
            if (Test-Path -LiteralPath $browserProfile) {
                Write-Warning "Temporary browser profile is still locked: $browserProfile"
            }
        }
    }
}
