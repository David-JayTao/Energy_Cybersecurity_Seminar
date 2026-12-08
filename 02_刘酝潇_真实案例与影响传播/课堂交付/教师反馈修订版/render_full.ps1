param([Parameter(Mandatory=$true)][string]$Name)
$ErrorActionPreference = 'Stop'
$source = Get-Item -LiteralPath (Join-Path $PSScriptRoot ($Name + '.pptx'))
$preview = Join-Path $PSScriptRoot 'previews'
[IO.Directory]::CreateDirectory($preview) | Out-Null
$app = New-Object -ComObject PowerPoint.Application
$deck = $app.Presentations.Open($source.FullName, -1, 0, 0)
try {
    if ($deck.Slides.Count -ne 10) { throw 'Expected ten slides.' }
    foreach ($slide in $deck.Slides) {
        $slide.Export((Join-Path $preview ("P{0}.png" -f ($slide.SlideIndex+10))), 'PNG', 1600, 900)
    }
    $deck.SaveAs([IO.Path]::ChangeExtension($source.FullName, '.pdf'), 32)
    Write-Output 'PowerPoint rendered 10 slides and the PDF.'
} finally {
    $deck.Close()
}
