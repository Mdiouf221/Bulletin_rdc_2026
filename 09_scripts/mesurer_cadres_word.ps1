param([Parameter(Mandatory=$true)][string]$DocxPath, [switch]$VerifierPlafonds)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.IO.Compression
$stream = [IO.File]::Open((Resolve-Path -LiteralPath $DocxPath).Path, 'Open', 'Read', 'ReadWrite, Delete')
try {
    $zip = New-Object IO.Compression.ZipArchive($stream)
    $xml = New-Object Xml.XmlDocument
    $xml.Load($zip.GetEntry('word/document.xml').Open())
} finally {
    if ($zip) { $zip.Dispose() }
    $stream.Dispose()
}
$ns = New-Object Xml.XmlNamespaceManager($xml.NameTable)
$ns.AddNamespace('wp','http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing')
$ns.AddNamespace('w','http://schemas.openxmlformats.org/wordprocessingml/2006/main')
$ns.AddNamespace('v','urn:schemas-microsoft-com:vml')
$ns.AddNamespace('o','urn:schemas-microsoft-com:office:office')
$rows = @(foreach ($frame in $xml.SelectNodes('//wp:extent | //w:object[o:OLEObject]/v:shape', $ns)) {
    $cell = [bool]$frame.SelectSingleNode('ancestor::w:tc', $ns)
    if ($frame.LocalName -eq 'extent') {
        $width = [double]$frame.cx / 12700
        $height = [double]$frame.cy / 12700
    } else {
        if ($frame.style -notmatch '(?:^|;)\s*width:\s*([\d.]+)pt') { throw "Largeur VML inconnue : $($frame.style)" }
        $width = [double]$Matches[1]
        if ($frame.style -notmatch '(?:^|;)\s*height:\s*([\d.]+)pt') { throw "Hauteur VML inconnue : $($frame.style)" }
        $height = [double]$Matches[1]
    }
    $limit = if ($cell) { 186 } else { 453 }
    [pscustomobject]@{
        Contexte = if ($cell) { 'Cellule' } else { 'Page' }
        LargeurPt = [math]::Round($width, 2)
        HauteurPt = [math]::Round($height, 2)
        HorsPlafond = $width -gt ($limit + 1) -or $width -le 0 -or $height -le 0
    }
})
if (!$rows.Count) { throw 'Aucun cadre DrawingML ou OLE dans le corps du document.' }
$rows | Group-Object Contexte, LargeurPt, HauteurPt, HorsPlafond | Select-Object Count, Name
if ($VerifierPlafonds -and ($rows | Where-Object HorsPlafond)) { throw 'Dimensions hors plafond nominal (tolerance : 1 pt).' }
