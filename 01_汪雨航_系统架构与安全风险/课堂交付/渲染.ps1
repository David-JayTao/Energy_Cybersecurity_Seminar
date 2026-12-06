param(
    [string]$Deck = (Join-Path $PSScriptRoot '第一部分_P01-P10_课堂终稿.pptx')
)
$ErrorActionPreference = 'Stop'
$preview = Join-Path $PSScriptRoot 'previews'
[IO.Directory]::CreateDirectory($preview) | Out-Null

$app = New-Object -ComObject PowerPoint.Application
$book = $app.Presentations.Open($Deck, -1, 0, 0)
try {
    if ($book.Slides.Count -ne 11) { throw '应为 11 页（封面 + P01–P10）。' }
    # 第 1 页导出为封面.png，其余按 P01–P10 命名
    $book.Slides.Item(1).Export((Join-Path $preview '封面.png'), 'PNG', 1600, 900)
    for ($i = 2; $i -le 11; $i++) {
        $name = 'P{0:D2}.png' -f ($i - 1)
        $book.Slides.Item($i).Export((Join-Path $preview $name), 'PNG', 1600, 900)
    }
    $book.SaveAs([IO.Path]::ChangeExtension($Deck, '.pdf'), 32)
    Write-Output 'PowerPoint 已导出 11 张预览图与 PDF。'
}
finally {
    $book.Close()
    $app.Quit()
}
