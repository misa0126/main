@echo off
setlocal
title YMM4 auto
set "SELF=%~f0"
set "HERE=%~dp0"
set "DROP=%~1"
powershell -NoProfile -STA -ExecutionPolicy Bypass -Command "Add-Type -AssemblyName System.Windows.Forms,System.IO.Compression,System.IO.Compression.FileSystem; $s=[IO.File]::ReadAllText($env:SELF,[Text.Encoding]::UTF8); Invoke-Expression $s.Substring($s.IndexOf('#'+'==PS=='))"
echo.
pause
exit /b
#==PS==
# 画像リストの「YMM4に並べる」から先を自動でやる(ユーザーの希望。2026年12月24日「工程めっちゃおおいんだけど１回で終わらない？」)。
#   1. 「ダウンロード」フォルダに 〜_画像入り.zip が来たら、決まった場所へ展開して YMM4 で開く
#   2. ユーザーが YMM4 で Ctrl+S を押すのを待つ(声を作れるのは YMM4 だけなので、ここは自動にしない)
#   3. 本当の声の長さで間をそろえた 〜_完成.ymmp を作り、YMM4 で開く
# 間のそろえ方は、画像リストの「間をそろえる」(html_sheet_template.html の alignVoices)と同じ。片方を直したら両方直す。
# 元の .ymmp は書きかえない。前に展開した open_in_ymm4.ymmp があれば、名前を変えて残す。
$ErrorActionPreference = 'Stop'
$Here = $env:HERE
$LogDir = Join-Path $Here '自動_記録'
$Seen = Join-Path $LogDir '終わったZIP.txt'
$WaitMemo = Join-Path $LogDir '待っている.txt'
$ExeMemo = Join-Path $LogDir 'YMM4の場所.txt'
$Log = Join-Path $LogDir ('記録_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.txt')
$PollMs = 1500
$GapSeconds = 6     # YMM4 を続けて2つ開くときに空ける時間
$SameSeconds = 15   # 同じセリフの声が、これだけ後の保存でもまだ無ければ、作れない声とみなす

Add-Type -TypeDefinition @'
using System;
using System.Collections.Generic;
using System.Globalization;
using System.IO;
using System.Runtime.InteropServices;
using System.Text;
using System.Text.RegularExpressions;
public static class YA {
  // 値の場所だけを覚える、小さな JSON 読み。書きかえるのは数字の所だけで、ほかの文字は1字も変えない
  class Node {
    public char Kind; public int Start, End;
    public Dictionary<string, Node> Map; public List<Node> List;
    public Node Get(string k) { Node n; return Map != null && Map.TryGetValue(k, out n) ? n : null; }
  }
  class Reader {
    string s; int p;
    public Reader(string text) { s = text; p = 0; }
    Exception Bad() { return new FormatException("YMM4のプロジェクトとして読めない(" + p + "文字目)"); }
    void Skip() { while (p < s.Length && (s[p] == ' ' || s[p] == '\n' || s[p] == '\r' || s[p] == '\t' || s[p] == '\uFEFF')) p++; }
    public Node All() { Node n = Value(); Skip(); if (p != s.Length) throw Bad(); return n; }
    void Str() {
      if (p >= s.Length || s[p] != '"') throw Bad();
      p++;
      while (true) {
        if (p >= s.Length) throw Bad();
        char c = s[p++];
        if (c == '\\') p++; else if (c == '"') return;
      }
    }
    Node Value() {
      Skip();
      if (p >= s.Length) throw Bad();
      Node n = new Node(); n.Start = p; char c = s[p];
      if (c == '{') {
        n.Kind = '{'; n.Map = new Dictionary<string, Node>(); p++; Skip();
        if (p < s.Length && s[p] == '}') p++;
        else while (true) {
          Skip(); int a = p; Str(); string key = s.Substring(a + 1, p - a - 2);
          Skip(); if (p >= s.Length || s[p] != ':') throw Bad(); p++;
          n.Map[key] = Value(); Skip();
          if (p >= s.Length) throw Bad();
          if (s[p] == ',') { p++; continue; }
          if (s[p] == '}') { p++; break; }
          throw Bad();
        }
      } else if (c == '[') {
        n.Kind = '['; n.List = new List<Node>(); p++; Skip();
        if (p < s.Length && s[p] == ']') p++;
        else while (true) {
          n.List.Add(Value()); Skip();
          if (p >= s.Length) throw Bad();
          if (s[p] == ',') { p++; continue; }
          if (s[p] == ']') { p++; break; }
          throw Bad();
        }
      } else if (c == '"') { n.Kind = '"'; Str(); }
      else {
        while (p < s.Length && ",]} \r\n\t".IndexOf(s[p]) < 0) p++;
        if (p == n.Start) throw Bad();
        string w = s.Substring(n.Start, p - n.Start); double d;
        if (w == "null") n.Kind = 'n';
        else if (w == "true" || w == "false") n.Kind = 'b';
        else if (double.TryParse(w, NumberStyles.Float, CultureInfo.InvariantCulture, out d)) n.Kind = '0';
        else throw Bad();
      }
      n.End = p; return n;
    }
  }
  static string Text(string s, Node n) {
    if (n == null || n.Kind != '"') return "";
    string raw = s.Substring(n.Start + 1, n.End - n.Start - 2);
    if (raw.IndexOf('\\') < 0) return raw;
    StringBuilder b = new StringBuilder();
    for (int i = 0; i < raw.Length; i++) {
      if (raw[i] != '\\') { b.Append(raw[i]); continue; }
      char c = raw[++i];
      if (c == 'u') { b.Append((char)int.Parse(raw.Substring(i + 1, 4), NumberStyles.HexNumber)); i += 4; }
      else b.Append(c == 'n' ? '\n' : c == 'r' ? '\r' : c == 't' ? '\t' : c == 'b' ? '\b' : c == 'f' ? '\f' : c);
    }
    return b.ToString();
  }
  static double Num(string s, Node n) {
    return n == null || n.Kind != '0' ? 0 : double.Parse(s.Substring(n.Start, n.End - n.Start), NumberStyles.Float, CultureInfo.InvariantCulture);
  }
  static double Seconds(string t) {
    Match m = Regex.Match(t, @"^(?:(\d+)\.)?(\d+):(\d+):(\d+(?:\.\d+)?)$");
    if (!m.Success) return 0;
    CultureInfo c = CultureInfo.InvariantCulture;
    return (m.Groups[1].Success ? double.Parse(m.Groups[1].Value, c) : 0) * 86400 + double.Parse(m.Groups[2].Value, c) * 3600
      + double.Parse(m.Groups[3].Value, c) * 60 + double.Parse(m.Groups[4].Value, c);
  }
  class Change { public Node Voice; public double End, Delta; public int Order; }
  class Edit { public int At, Cut; public string Put; }
  public class Result { public int Voices, Changed; public string[] Silent; public string Output; }
  static string Str(double v) { return v.ToString("0.################", CultureInfo.InvariantCulture); }
  static void Set(List<Edit> edits, string s, Node item, string key, double v) {
    Node n = item.Get(key); Edit e = new Edit();
    if (n != null) {
      if (n.Kind == '0' && Num(s, n) == v) return;
      e.At = n.Start; e.Cut = n.End - n.Start; e.Put = Str(v);
    } else {
      if (v == 0) return;
      e.At = item.End - 1; e.Cut = 0; e.Put = (item.Map.Count > 0 ? "," : "") + "\"" + key + "\": " + Str(v);
    }
    edits.Add(e);
  }
  static double Shift(List<Change> ch, double frame) { double d = 0; foreach (Change c in ch) { if (c.End <= frame) d += c.Delta; else break; } return d; }
  public static Result Align(string s) {
    Node root = new Reader(s).All(), tl = null, tls = root.Get("Timelines");
    if (tls != null && tls.List != null && tls.List.Count > 0) {
      double k = Num(s, root.Get("SelectedTimelineIndex"));
      tl = tls.List[k >= 0 && k < tls.List.Count && k == Math.Floor(k) ? (int)k : 0];
    } else tl = root.Get("Timeline");
    if (tl == null || tl.Map == null) throw new FormatException("YMM4のプロジェクトとして読めない");
    Node info = tl.Get("VideoInfo"), list = tl.Get("Items");
    double fps = info == null ? 0 : Num(s, info.Get("FPS")); if (fps == 0) fps = 60;
    List<Node> items = list == null || list.List == null ? new List<Node>() : list.List;
    List<Change> ch = new List<Change>(); List<string> silent = new List<string>(); int voices = 0;
    foreach (Node it in items) {
      if (!Text(s, it.Get("$type")).StartsWith("YukkuriMovieMaker.Project.Items.VoiceItem", StringComparison.Ordinal)) continue;
      voices++;
      double sec = Seconds(Text(s, it.Get("VoiceLength"))), len = Num(s, it.Get("Length"));
      Node cache = it.Get("VoiceCache");
      if (sec == 0 || cache == null || cache.Kind == 'n' || (cache.Kind == '"' && cache.End - cache.Start <= 2)) { silent.Add(Regex.Replace(Text(s, it.Get("Serif")), @"\s+", " ")); continue; }
      double target = Math.Max(1, Math.Floor((sec + Num(s, it.Get("AdditionalTime"))) * fps + 0.5));
      if (target != len) ch.Add(new Change { Voice = it, End = Num(s, it.Get("Frame")) + len, Delta = target - len, Order = ch.Count });
    }
    ch.Sort((a, b) => a.End != b.End ? a.End.CompareTo(b.End) : a.Order.CompareTo(b.Order));
    Dictionary<Node, double> own = new Dictionary<Node, double>(); foreach (Change c in ch) own[c.Voice] = c.Delta;
    List<Edit> edits = new List<Edit>(); double last = 0;
    foreach (Node it in items) {
      double start = Num(s, it.Get("Frame")), len = Num(s, it.Get("Length")), end = start + len;
      double ns = start + Shift(ch, start), d, nl = len;
      if (ch.Count > 0) {
        nl = Math.Max((own.TryGetValue(it, out d) ? ns + len + d : end + Shift(ch, end)) - ns, 1);
        Set(edits, s, it, "Frame", ns);
        if (it.Get("Length") != null) Set(edits, s, it, "Length", nl); else nl = 0;
      }
      last = Math.Max(last, ns + nl);
    }
    if (tl.Get("Length") != null && items.Count > 0) Set(edits, s, tl, "Length", last);
    edits.Sort((a, b) => a.At.CompareTo(b.At));
    StringBuilder o = new StringBuilder(s.Length + 1024); int at = 0;
    foreach (Edit e in edits) { o.Append(s, at, e.At - at); o.Append(e.Put); at = e.At + e.Cut; }
    o.Append(s, at, s.Length - at);
    return new Result { Voices = voices, Changed = ch.Count, Silent = silent.ToArray(), Output = o.ToString() };
  }
  public static string FilePathOf(string s) { return Text(s, new Reader(s).All().Get("FilePath")); }
  [DllImport("kernel32.dll")] static extern IntPtr GetStdHandle(int n);
  [DllImport("kernel32.dll")] static extern bool GetConsoleMode(IntPtr h, out uint m);
  [DllImport("kernel32.dll")] static extern bool SetConsoleMode(IntPtr h, uint m);
  // 黒い画面をクリックすると止まってしまう「簡易編集モード」(0x40)を切る。
  // 行ごとの入力(0x2)と打った字の表示(0x4)も切る。入っていると、黒い画面で Ctrl+S を押したとき、
  // Windows が文字の表示を止め、道具ごと止まる(2026年12月25日、ルー・リードで7分止まった)
  public static void NoQuickEdit() { IntPtr h = GetStdHandle(-10); uint m; if (GetConsoleMode(h, out m)) SetConsoleMode(h, (m & ~0x46u) | 0x80u); }
}
'@

function Say($text, $color = 'Gray') {
  Write-Host ((Get-Date -Format 'HH:mm:ss') + ' ' + $text) -ForegroundColor $color
  try { Add-Content -LiteralPath $Log -Value ((Get-Date -Format 'HH:mm:ss') + ' ' + $text) -Encoding UTF8 } catch { }
}

function Ring { try { [System.Media.SystemSounds]::Asterisk.Play() } catch { } }

function Get-Downloads {
  if ($env:YA_DOWNLOADS) { return $env:YA_DOWNLOADS }   # 試すとき用
  try {
    $v = (Get-Item -LiteralPath 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders').GetValue('{374DE290-123F-4565-9164-39C4925E467B}')
    if ($v -and (Test-Path -LiteralPath $v)) { return $v }
  } catch { }
  Join-Path $env:USERPROFILE 'Downloads'
}

# YMM4 の場所: 前に使った場所 → 今動いている YMM4 → .ymmp に関連付けられたもの → 自分で選ぶ
function Get-Registered {
  $ids = @()
  try { $ids += (Get-ItemProperty -LiteralPath 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\FileExts\.ymmp\UserChoice').ProgId } catch { }
  try { $ids += (Get-Item -LiteralPath 'Registry::HKEY_CLASSES_ROOT\.ymmp').GetValue('') } catch { }
  foreach ($id in $ids) {
    if (-not $id) { continue }
    try {
      $c = (Get-Item -LiteralPath "Registry::HKEY_CLASSES_ROOT\$id\shell\open\command").GetValue('')
      if ($c -match '^\s*"([^"]+\.exe)"' -or $c -match '^\s*(.+?\.exe)') { $Matches[1] }
    } catch { }
  }
}

function Find-Exe {
  $list = @()
  if (Test-Path -LiteralPath $ExeMemo) { $list += (Get-Content -LiteralPath $ExeMemo -Encoding UTF8 | Select-Object -First 1) }
  foreach ($p in @(Get-Process | Where-Object { $_.ProcessName -like 'YukkuriMovieMaker*' })) { try { $list += $p.MainModule.FileName } catch { } }
  $list += @(Get-Registered)
  foreach ($x in $list) {
    if ($x -and ([IO.Path]::GetFileName($x) -eq 'YukkuriMovieMaker.exe') -and (Test-Path -LiteralPath $x)) {
      Set-Content -LiteralPath $ExeMemo -Value $x -Encoding UTF8
      return $x
    }
  }
  Say 'YMM4の場所が分かりません。出てくる窓で YukkuriMovieMaker.exe を選んでください。' 'Yellow'
  $d = New-Object System.Windows.Forms.OpenFileDialog
  $d.Title = 'YukkuriMovieMaker.exe を選んでください'
  $d.Filter = 'YMM4|YukkuriMovieMaker.exe'
  if ($d.ShowDialog() -ne 'OK') { return $null }
  Set-Content -LiteralPath $ExeMemo -Value $d.FileName -Encoding UTF8
  $d.FileName
}

function Open-Ymm($path) {
  $script:LastFile = $path
  $script:LastProc = $null
  if ($env:YA_NOOPEN) { $script:LastOpen = Get-Date; Say "(開く) $path"; return }   # 試すとき用
  $script:LastOpen = Get-Date
  $exe = Find-Exe
  if ($exe) { $script:LastProc = Start-Process -PassThru -FilePath $exe -ArgumentList ('"' + $path + '"') -WorkingDirectory ([IO.Path]::GetDirectoryName($exe)) }
  else { Say "YMM4でこのファイルを開いてください: $path" 'Yellow' }
}

# ほかのソフトが書いている途中なら $null
function Read-Whole($path) {
  try {
    $f = [IO.File]::Open($path, 'Open', 'Read', 'Read')
    try { $r = New-Object IO.StreamReader($f, [Text.Encoding]::UTF8); $r.ReadToEnd() } finally { $f.Dispose() }
  } catch { $null }
}

function Get-Stamp($path) {
  $i = New-Object IO.FileInfo($path)
  if ($i.Exists) { '{0}|{1}' -f $i.Length, $i.LastWriteTimeUtc.Ticks } else { '' }
}

function Get-FreeName($dir, $stem) {
  $n = 1
  while ($true) {
    $p = Join-Path $dir ($stem + $(if ($n -gt 1) { $n } else { '' }) + '.ymmp')
    if (-not (Test-Path -LiteralPath $p)) { return $p }
    $n++
  }
}

# ZIP を展開して、開くファイルの場所を返す。中のプロジェクトに書いてある場所(FilePath)へ展開するので、画像の場所が合う
function Expand-Zip($zipPath) {
  $zip = [IO.Compression.ZipFile]::OpenRead($zipPath)
  try {
    $main = $zip.GetEntry('open_in_ymm4.ymmp')
    if (-not $main) { throw 'このZIPには open_in_ymm4.ymmp が入っていない' }
    $r = New-Object IO.StreamReader($main.Open(), [Text.Encoding]::UTF8)
    try { $text = $r.ReadToEnd() } finally { $r.Dispose() }
    $file = [YA]::FilePathOf($text)
    $cut = $file.LastIndexOfAny([char[]]'\/')
    if ($cut -lt 1 -or $file.Substring($cut + 1) -ne 'open_in_ymm4.ymmp' -or -not $file.Substring(0, $cut).EndsWith('_画像入り')) { throw "展開先が分からない($file)" }
    $dir = $file.Substring(0, $cut)
    $parent = [IO.Path]::GetDirectoryName($dir)
    if (-not (Test-Path -LiteralPath $parent)) { throw "プロジェクトのフォルダが見つからない($parent)。フォルダの名前や場所を変えていないか見てください" }
    [void][IO.Directory]::CreateDirectory((Join-Path $dir 'images'))
    if (Test-Path -LiteralPath $file) {
      $old = Join-Path $dir ('open_in_ymm4_前_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.ymmp')
      Move-Item -LiteralPath $file -Destination $old
      Say "  前のファイルは残しました: $([IO.Path]::GetFileName($old))"
    }
    $count = 0
    foreach ($e in $zip.Entries) {
      if ($e.FullName -match '^images/[^/\\:]+$' -and $e.Name -ne '..') {
        [IO.Compression.ZipFileExtensions]::ExtractToFile($e, (Join-Path (Join-Path $dir 'images') $e.Name), $true); $count++
      }
    }
    [IO.Compression.ZipFileExtensions]::ExtractToFile($main, $file, $true)
    # 展開したファイルの日付はZIPの中の日付になるので、今にする(保存されたかどうかを日付で見るため)
    [IO.File]::SetLastWriteTimeUtc($file, [DateTime]::UtcNow)
    Say "  展開しました(画像 $count 枚): $dir"
    $file
  } finally { $zip.Dispose() }
}

function New-Job($file) { @{ File = $file; Stamp = (Get-Stamp $file); Done = (Get-Stamp $file); Silent = $null; SilentAt = (Get-Date); Opened = $false; Procs = @() } }

# 完成ができたら、前の窓(open_in_ymm4)を閉じる(ユーザーの希望。2026年12月25日「完成が出来たら前の窓は勝手に閉じてくれない？」)。
# 右上の × を押すのと同じ閉じ方だけを使い、無理に終わらせない(保存していない直しがあれば、YMM4 が聞いてくれる)
function Get-YmmProcs { @(Get-Process -Name 'YukkuriMovieMaker' -ErrorAction SilentlyContinue) }

function Get-OldProcs($job) {
  $old = @($job.Procs | Where-Object { $_ -and -not $_.HasExited })
  # 自分で開き直した窓は、題に open_in_ymm4 とある窓が1つだけのときに限って、それとみなす
  if ($old.Count -eq 0 -and [IO.Path]::GetFileName($job.File) -eq 'open_in_ymm4.ymmp') {
    $t = @(Get-YmmProcs | Where-Object { $_.MainWindowTitle -like '*open_in_ymm4*' })
    if ($t.Count -eq 1) { $old = $t }
  }
  $old
}

function Step-Close {
  foreach ($c in @($Closing)) {
    $age = ((Get-Date) - $c.At).TotalSeconds
    if (-not $c.Asked) {
      # 「_完成」の窓が出るまで待つ。別の窓として開かなかったときは、いっしょに閉じてしまわないよう何もしない
      try { $c.New.Refresh() } catch { }
      if ($c.New.HasExited -or $age -gt 300) { [void]$Closing.Remove($c); Say "【$($c.Label)】前の窓(open_in_ymm4)は、自分で閉じてください。" 'Yellow'; continue }
      if ([Int64]$c.New.MainWindowHandle -eq 0 -or $age -lt $GapSeconds) { continue }
      foreach ($o in $c.Old) { try { $o.Refresh(); if (-not $o.HasExited) { [void]$o.CloseMainWindow() } } catch { } }
      $c.Asked = $true; $c.At = Get-Date
      continue
    }
    if (@($c.Old | Where-Object { -not $_.HasExited }).Count -eq 0) {
      [void]$Closing.Remove($c); Say "【$($c.Label)】前の窓(open_in_ymm4)を閉じました。"
    } elseif ($age -gt 20) {
      [void]$Closing.Remove($c)
      Say "【$($c.Label)】前の窓(open_in_ymm4)がまだ開いています。保存するか聞かれていたら「いいえ」で大丈夫です。" 'Yellow'
      Ring
    }
  }
}

# 黒い画面で押されたキーを見る
function Get-Keys {
  try { while ([Console]::KeyAvailable) { $k = [Console]::ReadKey($true); if ($k.Key -eq 'Enter') { 'Enter' } elseif ([int]$k.KeyChar -eq 19 -or ($k.Key -eq 'S' -and ($k.Modifiers -band [ConsoleModifiers]::Control))) { 'CtrlS' } } } catch { }
}

function Step-Keys {
  $keys = @(Get-Keys)
  if ($keys -contains 'CtrlS') { Say '★ここ(黒い画面)で Ctrl+S を押しても保存されません。YMM4の窓を1回クリックしてから押してください。' 'Yellow' }
  if ($keys -contains 'Enter' -and $script:LastFile -and ((Get-Date) - $script:LastOpen).TotalSeconds -ge $GapSeconds) {
    Say "もう一度開きます: $([IO.Path]::GetFileName($script:LastFile))" 'Cyan'
    Open-Ymm $script:LastFile
    foreach ($j in @($Jobs)) { if ($j.File -eq $script:LastFile) { $j.Procs += @($script:LastProc) } }
  }
}

function Get-Label($job) { [IO.Path]::GetFileName([IO.Path]::GetDirectoryName($job.File)) -replace '_画像入り$', '' }

# 待っている分を覚えておく(黒い画面を閉じて開き直しても、続きからできるように)
function Save-Jobs { try { [IO.File]::WriteAllLines($WaitMemo, [string[]]@($Jobs | ForEach-Object { $_.File + '|' + $_.Done })) } catch { } }

function Restore-Jobs {
  if (-not (Test-Path -LiteralPath $WaitMemo)) { return }
  foreach ($l in Get-Content -LiteralPath $WaitMemo -Encoding UTF8) {
    $a = $l.Split([char]'|')
    if ($a.Count -ne 3 -or -not (Test-Path -LiteralPath $a[0])) { continue }
    $j = New-Job $a[0]; $j.Done = $a[1] + '|' + $a[2]; $j.Stamp = $j.Done
    [void]$Jobs.Add($j)
  }
  if ($Jobs.Count) { Say "前の続きが $($Jobs.Count) 本あります: $(@($Jobs | ForEach-Object { Get-Label $_ }) -join '、')" 'Cyan' }
}

# 1本ずつ開く。一度に何本も開くと、どの窓で Ctrl+S を押したか分からなくなる
# (2026年12月24日、3本のうち1本しか保存されず、2本が待ちのまま残った)
function Open-Next {
  if ($Jobs.Count -eq 0 -or @($Jobs | Where-Object { $_.Opened }).Count) { return }
  $job = $Jobs[0]
  if ((Get-Stamp $job.File) -ne $job.Done) { return }   # 閉じているあいだに保存された分は、開かずに仕上げる
  $wait = $GapSeconds - ((Get-Date) - $script:LastOpen).TotalSeconds
  if ($wait -gt 0) { Start-Sleep -Milliseconds ([int]($wait * 1000)) }
  $job.Opened = $true
  Open-Ymm $job.File
  $job.Procs += @($script:LastProc)
  Say "★【$(Get-Label $job)】を開きました。声ができたら、その窓で Ctrl+S を押してください。" 'Cyan'
  if ($Jobs.Count -gt 1) { Say "  あと $($Jobs.Count - 1) 本あります。これが終わったら、次を自動で開きます。" 'Cyan' }
  Say '  開かないときは、この黒い画面で Enter を押してください。'
  Ring
}

# 間をそろえたファイルを作って開く。まだ声がそろっていなければ $false
function Complete-Job($job, $force) {
  $text = Read-Whole $job.File
  if ($null -eq $text) { return $null }
  $r = [YA]::Align($text)
  if ($r.Voices -eq 0) { throw 'このプロジェクトにはセリフがない' }
  if ($r.Silent.Count -gt 0 -and -not $force) {
    $key = $r.Silent -join "`n"
    $again = ($job.Silent -eq $key) -and (((Get-Date) - $job.SilentAt).TotalSeconds -ge $SameSeconds) -and ($r.Silent.Count -le $r.Voices / 2)
    if (-not $again) {
      if ($job.Silent -ne $key) { $job.Silent = $key; $job.SilentAt = Get-Date }
      Say "【$(Get-Label $job)】声がまだできていないセリフが $($r.Silent.Count) 個あります。少し($SameSeconds 秒くらい)待ってから、もう一度 Ctrl+S を押してください。" 'Yellow'
      foreach ($t in @($r.Silent | Select-Object -First 5)) { Say "  ・$t" }
      Ring
      return $false
    }
  }
  $dir = [IO.Path]::GetDirectoryName($job.File)
  $stem = [IO.Path]::GetFileName($dir) -replace '_画像入り$', ''
  $out = Get-FreeName $dir ($stem + '_完成')
  [IO.File]::WriteAllText($out, $r.Output, (New-Object Text.UTF8Encoding($true)))
  $old = @(Get-OldProcs $job)
  Open-Ymm $out   # 画面に文字を出すより先に開く
  $new = $script:LastProc
  $auto = $new -and $old.Count -gt 0
  if ($auto) { [void]$Closing.Add(@{ Label = $stem; Old = $old; New = $new; At = (Get-Date); Asked = $false }) }
  Say "【$stem】間をそろえました($($r.Voices)セリフのうち $($r.Changed) 個の長さを直した)" 'Green'
  if ($r.Silent.Count -gt 0) {
    Say "次の $($r.Silent.Count) 個は声が作れないので、長さを変えていません。この文字を Claude に送ってください:" 'Yellow'
    foreach ($t in $r.Silent) { Say "  ・$t" 'Yellow' }
  }
  Say "できあがり: $out" 'Green'
  Say '  開かないときは、この黒い画面で Enter を押してください。'
  Say ('  この「_完成」のほうで編集してください。前の窓(open_in_ymm4)は、' + $(if ($auto) { '「_完成」が開いたら自動で閉じます。' } else { '保存しないで閉じて大丈夫です。' }))
  Ring
  $true
}

function Step-Jobs {
  foreach ($job in @($Jobs)) {
    $now = Get-Stamp $job.File
    if (-not $now -or $now -eq $job.Done) { $job.Stamp = $now; continue }
    if ($now -ne $job.Stamp) { $job.Stamp = $now; continue }   # 書いている途中かもしれないので、もう1回見て同じなら読む
    try {
      $r = Complete-Job $job $false
      if ($null -eq $r) { continue }
      $job.Done = $now
      if ($r) { [void]$Jobs.Remove($job); if ($Jobs.Count -eq 0) { Say '全部終わりました。' 'Green' } }
      Save-Jobs
    } catch {
      $job.Done = $now
      Say "うまくいきませんでした: $($_.Exception.Message)" 'Red'
      Say '  もう一度 Ctrl+S を押すと、やり直します。' 'Yellow'
    }
  }
}

function Test-Free($path) { try { $f = [IO.File]::Open($path, 'Open', 'Read', 'None'); $f.Dispose(); $true } catch { $false } }

function Start-Zip($path) {
  Say "ZIPを見つけました: $([IO.Path]::GetFileName($path))" 'Cyan'
  $file = Expand-Zip $path
  foreach ($j in @($Jobs)) { if ($j.File -eq $file) { [void]$Jobs.Remove($j) } }
  [void]$Jobs.Add((New-Job $file))
  Save-Jobs
}

function Get-Key($f) { '{0}|{1}|{2}' -f $f.Name, $f.Length, $f.LastWriteTimeUtc.Ticks }

function Step-Zips {
  $files = @(Get-ChildItem -LiteralPath $Downloads -File -Filter '*.zip' | Where-Object { $_.Name -like '*_画像入り*.zip' } | Sort-Object LastWriteTimeUtc)
  foreach ($f in $files) {
    $key = Get-Key $f
    if ($Known.ContainsKey($key) -or $f.Length -eq 0 -or -not (Test-Free $f.FullName)) { continue }
    $Known[$key] = $true
    Add-Content -LiteralPath $Seen -Value $key -Encoding UTF8
    try { Start-Zip $f.FullName }
    catch { Say "うまくいきませんでした: $($_.Exception.Message)" 'Red'; Say '  いつものやり方(ZIPを「すべて展開」)でも開けます。' 'Yellow' }
  }
}

function Start-All {
  [void][IO.Directory]::CreateDirectory($LogDir)
  try { [YA]::NoQuickEdit() } catch { }
  $script:Downloads = Get-Downloads
  $script:Jobs = New-Object Collections.ArrayList
  $script:LastOpen = [DateTime]::MinValue
  $script:LastFile = $null
  $script:LastProc = $null
  $script:Closing = New-Object Collections.ArrayList
  $script:Known = @{}
  # 前に終わったZIPは開き直さない。初めてのときは、30分より前にダウンロードしたZIPを終わったことにする
  if (Test-Path -LiteralPath $Seen) { foreach ($l in Get-Content -LiteralPath $Seen -Encoding UTF8) { $Known[$l] = $true } }
  $limit = [DateTime]::UtcNow.AddMinutes(-30)
  foreach ($f in @(Get-ChildItem -LiteralPath $Downloads -File -Filter '*.zip' | Where-Object { $_.Name -like '*_画像入り*.zip' -and $_.LastWriteTimeUtc -lt $limit })) { $Known[(Get-Key $f)] = $true }
  Write-Host ''
  Write-Host '  画像リストの「YMM4に並べる」のあとを、自動でやります。この黒い画面は開いたままにしてください。' -ForegroundColor White
  Write-Host ''
  Write-Host '  あなたがすること'
  Write-Host '   1. YMM4で台本を読み込んで、保存する'
  Write-Host '   2. 画像リストで「YMM4に並べる」→ ZIPをダウンロードする'
  Write-Host '   3. YMM4が開いて声ができたら、Ctrl+S を押す'
  Write-Host '      (この黒い画面ではなく、YMM4の窓をクリックしてから押す)'
  Write-Host '  終わるときは、この画面を閉じてください。'
  Write-Host ''
  Restore-Jobs
  if ($env:DROP) {
    try {
      if ($env:DROP -like '*.zip') { $f = Get-Item -LiteralPath $env:DROP; $Known[(Get-Key $f)] = $true; Start-Zip $f.FullName }
      elseif ($env:DROP -like '*.ymmp') { [void](Complete-Job (New-Job $env:DROP) $true) }
      else { Say 'ここに重ねられるのは、画像入りのZIPか .ymmp だけです。' 'Yellow' }
    } catch { Say "うまくいきませんでした: $($_.Exception.Message)" 'Red' }
  }
  Say '道具の版: 4'
  Say "見張っています: $Downloads"
  $end = if ($env:YA_SECONDS) { (Get-Date).AddSeconds([double]$env:YA_SECONDS) } else { [DateTime]::MaxValue }
  while ((Get-Date) -lt $end) {
    try { Step-Keys; Step-Zips; Step-Jobs; Step-Close; Open-Next } catch { Say "見張りでつまずきました(続けます): $($_.Exception.Message)" 'Yellow' }
    Start-Sleep -Milliseconds $PollMs
  }
}

try { Start-All } catch { Say "止まりました: $($_.Exception.Message)" 'Red' }
