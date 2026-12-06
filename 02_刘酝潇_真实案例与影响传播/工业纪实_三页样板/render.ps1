$ErrorActionPreference = 'Stop'
$preview = Join-Path $PSScriptRoot '预览图'
[IO.Directory]::CreateDirectory($preview) | Out-Null
$source = Get-ChildItem -LiteralPath $PSScriptRoot -Filter '*.pptx' | Select-Object -First 1
$app = New-Object -ComObject PowerPoint.Application
$deck = $null
try {
    $deck = $app.Presentations.Open($source.FullName, -1, 0, 0)
    $pages = @('P12','P13','P19')
    if ($deck.Slides.Count -ne 3) { throw 'Expected three slides.' }
    foreach ($slide in $deck.Slides) {
        $slide.Export((Join-Path $preview ($pages[$slide.SlideIndex-1]+'.png')), 'PNG', 1600, 900)
    }
    Write-Output 'Rendered three slides.'
} finally {
    if ($deck) { $deck.Close() }
}
