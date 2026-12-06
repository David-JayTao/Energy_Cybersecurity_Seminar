param([Parameter(Mandatory=$true)][string]$Deck,[Parameter(Mandatory=$true)][string]$Preview,[string]$Pdf)
$ErrorActionPreference = 'Stop'
$deckPath = (Resolve-Path -LiteralPath $Deck).Path
$previewPath = [IO.Path]::GetFullPath($Preview)
[IO.Directory]::CreateDirectory($previewPath) | Out-Null
$app = New-Object -ComObject PowerPoint.Application
$deckObject = $null
try {
    $deckObject = $app.Presentations.Open($deckPath, -1, 0, 0)
    foreach ($slide in $deckObject.Slides) {
        $number = $slide.SlideIndex + 10
        $slide.Export((Join-Path $previewPath ("P{0}.png" -f $number)), 'PNG', 1600, 900)
    }
    if ($Pdf) { $deckObject.SaveAs([IO.Path]::GetFullPath($Pdf), 32) }
    Write-Output ("PowerPoint rendered {0} slides." -f $deckObject.Slides.Count)
} finally {
    if ($deckObject) { $deckObject.Close() }
    if ($app.Presentations.Count -eq 0) { $app.Quit() }
}
