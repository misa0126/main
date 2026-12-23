@echo off
setlocal
title YMM4 auto export
set "SELF=%~f0"
set "HERE=%~dp0"
powershell -NoProfile -STA -ExecutionPolicy Bypass -Command "Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes,System.Windows.Forms,System.Drawing; $s=[IO.File]::ReadAllText($env:SELF,[Text.Encoding]::UTF8); Invoke-Expression $s.Substring($s.IndexOf('#'+'==PS=='))"
echo.
pause
exit /b
#==PS==
# YMM4 で保存したプロジェクト(.ymmp)を、フォルダに入れた分だけ順番に動画にする。
# YMM4 にはコマンドで出力する機能がないので、Windows の画面操作の仕組み(UI Automation)で
# 「ファイル → 動画出力 → 出力 → 名前を付けて保存」を代わりに押す。
$ErrorActionPreference = 'Stop'
$Here = $env:HERE.TrimEnd('\')
$InDir = Join-Path $Here '1_ここに入れる'
$OutDir = Join-Path $Here '2_できた動画'
$DoneDir = Join-Path $Here '3_出力が終わったプロジェクト'
$LogDir = Join-Path $Here '記録'
$ExeMemo = Join-Path $LogDir 'YMM4の場所.txt'
$Log = Join-Path $LogDir ('記録_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.txt')
$LoadSeconds = 600      # プロジェクトを開くまで待つ時間
$StallMinutes = 30      # 出力がこの時間まったく進まなければ失敗にする
$MaxHours = 8           # 1本にかけてよい時間
$PollSeconds = 3
$QuickSeconds = 9       # 動画が最後まで書けていて、YMM4 がファイルを手放していれば、これだけで次へ進む
$CloseSeconds = 12      # YMM4 が自分で閉じるのを待つ時間
$DoneSeconds = 30       # この時間、大きさが変わらずYMM4も休んでいたら、できあがり

Add-Type -TypeDefinition @'
using System;
using System.Text;
using System.Collections.Generic;
using System.Runtime.InteropServices;
public static class YW {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll")] static extern bool EnumChildWindows(IntPtr h, EnumProc p, IntPtr l);
  [DllImport("user32.dll")] static extern uint GetWindowThreadProcessId(IntPtr h, out uint pid);
  [DllImport("user32.dll")] static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] static extern int GetDlgCtrlID(IntPtr h);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetClassNameW(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern IntPtr SendMessageW(IntPtr h, uint m, IntPtr w, string l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode, EntryPoint="SendMessageW")] static extern IntPtr SendGet(IntPtr h, uint m, IntPtr w, StringBuilder l);
  [DllImport("user32.dll", CharSet=CharSet.Unicode)] static extern int GetWindowTextW(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool PostMessageW(IntPtr h, uint m, IntPtr w, IntPtr l);
  [DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);
  [DllImport("kernel32.dll")] static extern IntPtr GetStdHandle(int n);
  [DllImport("kernel32.dll")] static extern bool GetConsoleMode(IntPtr h, out uint m);
  [DllImport("kernel32.dll")] static extern bool SetConsoleMode(IntPtr h, uint m);
  public static IntPtr[] Tops(int pid) {
    var r = new List<IntPtr>();
    EnumWindows((h, l) => { uint p; GetWindowThreadProcessId(h, out p); if (p == (uint)pid && IsWindowVisible(h)) r.Add(h); return true; }, IntPtr.Zero);
    return r.ToArray();
  }
  public static string Cls(IntPtr h) { var s = new StringBuilder(256); GetClassNameW(h, s, 256); return s.ToString(); }
  public static string Title(IntPtr h) { var s = new StringBuilder(1024); GetWindowTextW(h, s, 1024); return s.ToString(); }
  public static IntPtr Child(IntPtr h, int id, string cls) {
    IntPtr f = IntPtr.Zero;
    EnumChildWindows(h, (c, l) => { if (GetDlgCtrlID(c) == id && Cls(c) == cls) { f = c; return false; } return true; }, IntPtr.Zero);
    return f;
  }
  // 書いている途中のファイルは、フォルダの一覧では 0 のままのことがあるので、本当の大きさを直接聞く
  [DllImport("kernel32.dll", CharSet=CharSet.Unicode, SetLastError=true)] static extern IntPtr CreateFileW(string n, uint a, uint sh, IntPtr sec, uint c, uint f, IntPtr t);
  [DllImport("kernel32.dll")] static extern bool GetFileSizeEx(IntPtr h, out long n);
  [DllImport("kernel32.dll")] static extern bool CloseHandle(IntPtr h);
  public static long Size(string path) {
    IntPtr h = CreateFileW(path, 0, 7, IntPtr.Zero, 3, 0, IntPtr.Zero);
    if (h == (IntPtr)(-1)) return -1;
    long n; bool ok = GetFileSizeEx(h, out n); CloseHandle(h);
    return ok ? n : -1;
  }
  // mp4 が最後まで書けているか(目次の moov があり、中の箱がファイルの終わりまでぴったり続く)
  public static bool Mp4Done(string path) {
    try {
      using (var f = new System.IO.FileStream(path, System.IO.FileMode.Open, System.IO.FileAccess.Read, (System.IO.FileShare)7)) {
        long pos = 0, len = f.Length; bool moov = false, mdat = false;
        var b = new byte[16];
        while (pos + 8 <= len) {
          f.Position = pos;
          if (f.Read(b, 0, 16) < 8) return false;
          long n = 0;
          for (int i = 0; i < 4; i++) n = n * 256 + b[i];
          string t = Encoding.ASCII.GetString(b, 4, 4);
          if (n == 1) { n = 0; for (int i = 8; i < 16; i++) n = n * 256 + b[i]; }
          if (n < 8) return false;
          if (t == "moov") moov = true;
          if (t == "mdat") mdat = true;
          pos += n;
        }
        return moov && mdat && pos == len;
      }
    } catch { return false; }
  }
  // 全部選んで、キーで打ったのと同じように入れかえる。WM_SETTEXT だけだと、見た目は変わっても、
  // 保存の窓が元の名前のまま別の場所へ保存することがあった
  [DllImport("user32.dll", EntryPoint="SendMessageW")] static extern IntPtr SendPtr(IntPtr h, uint m, IntPtr w, IntPtr l);
  [DllImport("user32.dll")] static extern IntPtr GetParent(IntPtr h);
  public static void SetText(IntPtr h, string t) {
    SendPtr(h, 0x0007, IntPtr.Zero, IntPtr.Zero);
    SendPtr(h, 0x00B1, IntPtr.Zero, (IntPtr)(-1));
    SendMessageW(h, 0x00C2, (IntPtr)1, t);
    if (GetText(h) != t) SendMessageW(h, 0x000C, IntPtr.Zero, t);
    SendPtr(GetParent(h), 0x0111, (IntPtr)((0x0300 << 16) | GetDlgCtrlID(h)), h);
  }
  // 出力を始めてから新しくできた動画ファイルを、パソコン全体で覚えておく
  static List<System.IO.FileSystemWatcher> eyes = new List<System.IO.FileSystemWatcher>();
  static List<string> born = new List<string>();
  static void Add(string path) {
    string e = "";
    try { e = System.IO.Path.GetExtension(path).ToLowerInvariant(); } catch { }
    if (Array.IndexOf(new[] { ".mp4", ".avi", ".wmv", ".mov", ".webm", ".mkv" }, e) < 0) return;
    lock (born) { if (!born.Contains(path)) born.Add(path); }
  }
  public static void Watch(string[] roots) {
    Unwatch();
    lock (born) born.Clear();
    foreach (var root in roots) {
      try {
        var w = new System.IO.FileSystemWatcher(root);
        w.IncludeSubdirectories = true;
        w.InternalBufferSize = 65536;
        w.NotifyFilter = System.IO.NotifyFilters.FileName;
        w.Created += (o, a) => Add(a.FullPath);
        w.Renamed += (o, a) => Add(a.FullPath);
        w.EnableRaisingEvents = true;
        eyes.Add(w);
      } catch { }
    }
  }
  public static void Unwatch() { foreach (var w in eyes) { try { w.Dispose(); } catch { } } eyes.Clear(); }
  public static string[] Born() { lock (born) return born.ToArray(); }
  public static string GetText(IntPtr h) { var s = new StringBuilder(4096); SendGet(h, 0x000D, (IntPtr)4096, s); return s.ToString(); }
  // 黒い画面をクリックすると止まってしまう「簡易編集モード」を切る
  public static void NoQuickEdit() { var h = GetStdHandle(-10); uint m; if (GetConsoleMode(h, out m)) SetConsoleMode(h, (m & ~0x40u) | 0x80u); }
}
'@

$AE = [System.Windows.Automation.AutomationElement]
$Scope = [System.Windows.Automation.TreeScope]
$CT = [System.Windows.Automation.ControlType]

function Say($text, $color = 'Gray') {
  Write-Host ((Get-Date -Format 'HH:mm:ss') + ' ' + $text) -ForegroundColor $color
  Add-Content -LiteralPath $Log -Value ((Get-Date -Format 'HH:mm:ss') + ' ' + $text) -Encoding UTF8
}

function Get-Ymm { @(Get-Process | Where-Object { $_.ProcessName -like 'YukkuriMovieMaker*' }) }

function Get-Tops { foreach ($p in Get-Ymm) { foreach ($h in [YW]::Tops($p.Id)) { $h } } }

function Find-In($element, $type, [scriptblock]$test) {
  $cond = New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, $type)
  foreach ($e in $element.FindAll($Scope::Descendants, $cond)) {
    try { if (& $test $e.Current.Name) { return $e } } catch { }
  }
}

function Find-Any($type, [scriptblock]$test) {
  foreach ($h in @(Get-Tops)) {
    if ([YW]::Cls($h) -eq '#32770') { continue }
    try { $e = Find-In ($AE::FromHandle($h)) $type $test } catch { $e = $null }
    if ($e) { return [pscustomobject]@{ Handle = $h; Element = $e } }
  }
}

function Wait-For([int]$seconds, [string]$what, [scriptblock]$get) {
  $end = (Get-Date).AddSeconds($seconds)
  while ($true) {
    $r = & $get
    if ($r) { return $r }
    if (@(Get-Ymm).Count -eq 0) { throw "YMM4が途中で閉じた($what)" }
    if ((Get-Date) -gt $end) { throw "$what が $seconds 秒待っても出てこない" }
    Start-Sleep -Milliseconds 700
  }
}

function Press($element) {
  $element.GetCurrentPattern([System.Windows.Automation.InvokePattern]::Pattern).Invoke()
}

# うまくいかなかったときに、あとで原因が分かるよう画面の様子を残す
function Save-Scene($name) {
  $base = Join-Path $LogDir ((Get-Date -Format 'yyyyMMdd_HHmmss') + '_' + $name)
  try {
    $b = [System.Windows.Forms.SystemInformation]::VirtualScreen
    $bmp = New-Object System.Drawing.Bitmap($b.Width, $b.Height)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.CopyFromScreen($b.Left, $b.Top, 0, 0, $bmp.Size)
    $bmp.Save($base + '.png')
    $g.Dispose(); $bmp.Dispose()
  } catch { Say "  (画面の写真は残せなかった: $($_.Exception.Message))" }
  foreach ($h in @(Get-Tops)) {
    Say ('  窓: [' + [YW]::Cls($h) + '] ' + [YW]::Title($h))
    try {
      $n = 0
      foreach ($t in @($CT::Button, $CT::Text)) {
        $cond = New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, $t)
        foreach ($e in $AE::FromHandle($h).FindAll($Scope::Descendants, $cond)) {
          if ($e.Current.Name -and $n -lt 40) { $n++; Add-Content -LiteralPath $Log -Value ('      ' + $e.Current.Name) -Encoding UTF8 }
        }
      }
    } catch { }
  }
}

# この道具が開いた YMM4 を閉じる(プロジェクトは保存済みなので、保存の確認には「いいえ」)
# 本体の窓の中は探さない(タイムラインの部品が何百個もあり、探すだけで何分もかかることがある)
function Close-Ymm {
  $begin = Get-Date
  $asked = $begin.AddSeconds(-60)
  while (@(Get-Ymm).Count -gt 0 -and ((Get-Date) - $begin).TotalSeconds -lt $CloseSeconds) {
    $main = @(Get-Ymm | ForEach-Object { $_.MainWindowHandle })
    $no = $null
    foreach ($h in @(Get-Tops | Where-Object { $main -notcontains $_ })) {
      $no = Find-No $h
      if ($no) { try { Press $no } catch { }; break }
    }
    if (-not $no -and ((Get-Date) - $asked).TotalSeconds -ge 4) {
      $asked = Get-Date
      foreach ($h in @(Get-Tops)) { Send-Close $h }
    }
    Start-Sleep -Milliseconds 500
  }
  $left = @(Get-Ymm)
  if ($left.Count -gt 0) {
    Say '  YMM4が閉じないので、終了させます'
    $left | Stop-Process -Force -ErrorAction SilentlyContinue
    Start-Sleep -Seconds 2
  }
}

function Send-Close($h) { [void][YW]::PostMessageW($h, 0x10, [IntPtr]::Zero, [IntPtr]::Zero) }

function Find-No($h) {
  try { Find-In ($AE::FromHandle($h)) $CT::Button { param($n) $n -match '^(いいえ|保存しない|保存せず)' } } catch { }
}

function Get-Registered {
  $ids = @()
  foreach ($k in 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\FileExts\.ymmp\UserChoice') {
    try { $ids += (Get-ItemProperty -LiteralPath $k).ProgId } catch { }
  }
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
  foreach ($p in Get-Ymm) { try { $list += $p.MainModule.FileName } catch { } }
  $list += @(Get-Registered)
  foreach ($x in $list) {
    if ($x -and ([IO.Path]::GetFileName($x) -eq 'YukkuriMovieMaker.exe') -and (Test-Path -LiteralPath $x)) {
      Set-Content -LiteralPath $ExeMemo -Value $x -Encoding UTF8
      return $x
    }
  }
  Write-Host 'YMM4の場所が分かりません。出てくる窓で YukkuriMovieMaker.exe を選んでください。' -ForegroundColor Yellow
  $d = New-Object System.Windows.Forms.OpenFileDialog
  $d.Title = 'YukkuriMovieMaker.exe を選んでください'
  $d.Filter = 'YMM4|YukkuriMovieMaker.exe'
  if ($d.ShowDialog() -ne 'OK') { throw 'YMM4が選ばれなかったので、やめました' }
  Set-Content -LiteralPath $ExeMemo -Value $d.FileName -Encoding UTF8
  return $d.FileName
}

# プロジェクトの中で使っている素材のうち、見つからないファイル
function Get-Missing($path) {
  $text = [IO.File]::ReadAllText($path, [Text.Encoding]::UTF8)
  $seen = @{}
  foreach ($m in [regex]::Matches($text, '"[A-Za-z]*(?:FilePath|Source)"\s*:\s*"((?:[^"\\]|\\.)+)"')) {
    $f = [regex]::Unescape($m.Groups[1].Value)
    if ($f -notmatch '^([A-Za-z]:\\|\\\\)' -or $f -like '*.ymmp' -or $seen.ContainsKey($f)) { continue }
    $seen[$f] = $true
    if (-not (Test-Path -LiteralPath $f)) { $f }
  }
}

function Get-Queue { @(Get-ChildItem -LiteralPath $InDir -File | Where-Object { $_.Extension -eq '.ymmp' } | Sort-Object Name) }

# 同じ名前があれば _2、_3 … を付ける(前の動画は消さない)
function Get-Free($dir, $stem, $ext) {
  $p = Join-Path $dir ($stem + $ext)
  $n = 2
  while (Test-Path -LiteralPath $p) { $p = Join-Path $dir ($stem + '_' + $n + $ext); $n++ }
  return $p
}

function Get-Minutes($path) {
  try {
    $shell = New-Object -ComObject Shell.Application
    $item = $shell.NameSpace([IO.Path]::GetDirectoryName($path)).ParseName([IO.Path]::GetFileName($path))
    $v = $item.ExtendedProperty('System.Media.Duration')
    if ($v) { return [TimeSpan]::FromTicks([int64]$v) }
  } catch { }
}

function Test-Free($path) {
  try { $s = [IO.File]::Open($path, 'Open', 'Read', 'None'); $s.Close(); return $true } catch { return $false }
}

function Get-Size($files) {
  $sum = [int64]0
  foreach ($f in $files) { $sum += [math]::Max([int64]$f.Length, [YW]::Size($f.FullName)) }
  return $sum
}

# 出力を始めてから、作業フォルダの外に新しくできた動画。$names があれば、名前がそれで始まるものだけ
function Get-Strays($work, $names) {
  $r = foreach ($p in [YW]::Born()) {
    if ($p.StartsWith($work) -or -not (Test-Path -LiteralPath $p -PathType Leaf)) { continue }
    $n = [IO.Path]::GetFileName($p)
    if ($null -ne $names -and @($names | Where-Object { $_ -and $n.StartsWith($_) }).Count -eq 0) { continue }
    Get-Item -LiteralPath $p -Force
  }
  $r | Sort-Object { Get-Size @($_) } -Descending | Select-Object -First 1
}

# 出力の進み具合を見張る。YMM4 が働いているあいだは、絶対に閉じない。
# 終わり = ファイルが閉じられて、大きさが変わらず、YMM4 も休んでいる
function Wait-Export($work, $names = @()) {
  $told = $false; $said = $false
  $start = Get-Date
  $lastMove = $start; $still = $start; $shown = $start; $quiet = $start; $tick = $start
  $lastSize = [int64]-1; $lastCpu = -1.0
  while ($true) {
    Start-Sleep -Seconds $PollSeconds
    $ps = @(Get-Ymm)
    if ($ps.Count -eq 0) { throw '出力の途中でYMM4が自分で閉じた(YMM4が落ちた)' }
    # 作業フォルダになければ、ほかの場所に新しくできた動画を探す(名前が合うものを先に)
    $files = @(Get-ChildItem -LiteralPath $work -File)
    $sure = $true
    if ($files.Count -eq 0) {
      $files = @(Get-Strays $work $names)
      if ($files.Count -eq 0) { $sure = $false; $files = @(Get-Strays $work $null) }
      if ($files.Count -gt 0 -and -not $told) {
        $told = $true
        Say "  (動画は別の場所に保存されています: $($files[0].FullName))" 'Yellow'
      }
    }
    $size = Get-Size $files
    $cpu = [double](($ps | ForEach-Object { $_.TotalProcessorTime.TotalSeconds } | Measure-Object -Sum).Sum)
    $now = Get-Date
    $rate = 0.0
    if ($lastCpu -ge 0) { $rate = ($cpu - $lastCpu) / [math]::Max(0.1, ($now - $tick).TotalSeconds) }
    $lastCpu = $cpu; $tick = $now
    if ($size -ne $lastSize) { $lastSize = $size; $still = $now; $lastMove = $now }
    if ($rate -ge 0.3) { $quiet = $now; $lastMove = $now }
    $busy = @(Get-Tops | Where-Object { [YW]::Title($_) -like '*Progress*' }).Count -gt 0
    $stillSec = ($now - $still).TotalSeconds
    $quietSec = ($now - $quiet).TotalSeconds
    # 動画が最後まで書けていて、YMM4 がもうそのファイルを開いていなければ、すぐ次へ進む
    # (YMM4 がまだ開いたままでも、休んでいれば書き終わっている)
    if ($size -gt 0 -and $stillSec -ge $QuickSeconds) {
      $full = @($files | Where-Object { -not [YW]::Mp4Done($_.FullName) }).Count -eq 0
      $loose = @($files | Where-Object { -not (Test-Free $_.FullName) }).Count -eq 0
      if ($full -and (($sure -and $loose) -or $quietSec -ge $QuickSeconds)) { return $files }
      if (-not $said -and $quietSec -ge $QuickSeconds) {
        $said = $true
        Say "  書き終わったか確かめています(最後まで書けた: $full、手放した: $loose、進み具合の窓: $busy)"
      }
    }
    # 動画が最後まで書けていれば、窓が残っていても、YMM4 が何かしていても、次へ進む
    if ($size -gt 0 -and $stillSec -ge $DoneSeconds) {
      if (($sure -or $quietSec -ge $DoneSeconds) -and @($files | Where-Object { [YW]::Mp4Done($_.FullName) }).Count -gt 0) { return $files }
      if (-not $busy -and $stillSec -ge 10 * $DoneSeconds -and $quietSec -ge 20 * $DoneSeconds) { return $files }
    }
    if (-not $busy -and $size -gt 0 -and $stillSec -ge $DoneSeconds -and $quietSec -ge $DoneSeconds) {
      if (@($files | Where-Object { -not (Test-Free $_.FullName) }).Count -eq 0) { return $files }
    }
    if ($files.Count -eq 0 -and $quietSec -ge 10 * $DoneSeconds) { throw '動画の保存先が見つからない(YMM4は休んでいるのに、新しい動画がどこにもない)' }
    if (($now - $lastMove).TotalMinutes -ge $StallMinutes) { throw "出力が $StallMinutes 分のあいだ進まない" }
    if (($now - $start).TotalHours -ge $MaxHours) { throw "出力が $MaxHours 時間たっても終わらない" }
    if (($now - $shown).TotalMinutes -ge 2) {
      $shown = $now
      Say ('  出力中… {0:N0} 分たった / {1:N0} MB (ファイル {2} 個、YMM4の働き {3:N1}、進み具合の窓 {4})' -f ($now - $start).TotalMinutes, ($size / 1MB), $files.Count, $rate, $busy)
    }
  }
}

# 作業フォルダの動画を「2_できた動画」へ移す
function Save-Videos($work, $found = $null, $names = @(), $stem = '') {
  if ($found -and -not $found.FullName.StartsWith($work)) {
    $to = $found.FullName
    # 名前が合う動画だけ移す。合わないものは、ほかの物かもしれないので動かさない
    if (@($names | Where-Object { $_ -and $found.Name.StartsWith($_) }).Count -gt 0) {
      $to = Get-Free $OutDir $stem $found.Extension
      try { Move-Item -LiteralPath $found.FullName -Destination $to } catch {
        Say "  (移せなかったので、元の場所に置いておきます: $($found.FullName))" 'Yellow'
        $to = $found.FullName
      }
    } else { Say "  (動画はここにあります: $to)" 'Yellow' }
    return [pscustomobject]@{ Path = $to; Time = (Get-Minutes $to); Done = [YW]::Mp4Done($to) }
  }
  $main = Get-ChildItem -LiteralPath $work -File | Sort-Object Length -Descending | Select-Object -First 1
  if (-not $main) { throw '動画のファイルが見つからない' }
  $time = Get-Minutes $main.FullName
  $saved = $null
  foreach ($f in @(Get-ChildItem -LiteralPath $work -File)) {
    $to = Get-Free $OutDir $f.BaseName $f.Extension
    for ($i = 1; $true; $i++) {
      try { Move-Item -LiteralPath $f.FullName -Destination $to; break } catch { if ($i -ge 10) { throw }; Start-Sleep -Seconds 3 }
    }
    if ($f.FullName -eq $main.FullName) { $saved = $to }
  }
  return [pscustomobject]@{ Path = $saved; Time = $time; Done = [YW]::Mp4Done($saved) }
}

function Export-One($file) {
  $stem = $file.BaseName
  $work = Join-Path $OutDir ('作業中_' + [guid]::NewGuid().ToString('N').Substring(0, 8))
  [void](New-Item -ItemType Directory -Path $work)
  try {
    Say '  YMM4で開いています'
    Start-Process -FilePath $Exe -ArgumentList ('"' + $file.FullName + '"') -WorkingDirectory (Split-Path $Exe)
    Start-Sleep -Seconds 5
    [void](Wait-For $LoadSeconds "プロジェクト「$stem」の名前" {
      foreach ($h in @(Get-Tops)) {
        if ([YW]::Title($h).Contains($stem)) { return $true }
        try {
          $c = New-Object System.Windows.Automation.PropertyCondition($AE::ControlTypeProperty, $CT::StatusBar)
          foreach ($bar in $AE::FromHandle($h).FindAll($Scope::Descendants, $c)) {
            if (Find-In $bar $CT::Text { param($n) $n -and $n.Contains($stem) }) { return $true }
          }
        } catch { }
      }
    })
    Start-Sleep -Seconds 15

    Say '  「ファイル → 動画出力」を開いています'
    $menu = Wait-For 60 '「ファイル」のメニュー' { Find-Any $CT::MenuItem { param($n) $n -like 'ファイル*' } }
    $menu.Element.GetCurrentPattern([System.Windows.Automation.ExpandCollapsePattern]::Pattern).Expand()
    Start-Sleep -Seconds 1
    $item = Wait-For 30 '「動画出力」のメニュー' { Find-Any $CT::MenuItem { param($n) $n -like '動画出力*' } }
    Press $item.Element
    $button = Wait-For 60 '〔出力〕ボタン' { Find-Any $CT::Button { param($n) $n -eq '出力' } }
    Start-Sleep -Seconds 2
    Press $button.Element

    $target = Join-Path $work ($stem + '.mp4')
    $dialog = Wait-For 60 '「名前を付けて保存」の窓' {
      foreach ($h in @(Get-Tops)) {
        if ([YW]::Cls($h) -eq '#32770' -and [YW]::Child($h, 1001, 'Edit') -ne [IntPtr]::Zero) { return $h }
      }
    }
    Start-Sleep -Seconds 2
    $edit = [YW]::Child($dialog, 1001, 'Edit')
    $names = @($stem, [IO.Path]::GetFileNameWithoutExtension([YW]::GetText($edit)))
    Say "  保存の窓に初めに入っていた名前: $([YW]::GetText($edit))"
    [YW]::SetText($edit, $target)
    Start-Sleep -Milliseconds 500
    if ([YW]::GetText($edit) -ne $target) { throw '保存する名前を書きこめない' }
    [YW]::Watch([string[]]@([IO.DriveInfo]::GetDrives() | Where-Object { $_.IsReady -and $_.DriveType -ne 'CDRom' } | ForEach-Object { $_.RootDirectory.FullName }))
    [void][YW]::PostMessageW([YW]::Child($dialog, 1, 'Button'), 0xF5, [IntPtr]::Zero, [IntPtr]::Zero)

    [void](Wait-For 60 '保存の窓が閉じるの' { @(Get-Tops) -notcontains $dialog })
    Say '  出力中です'
    $found = @(Wait-Export $work $names)[0]

    Say '  出力が終わりました。YMM4を閉じています'
    Close-Ymm
    Say '  動画を移しています'
    return (Save-Videos $work $found $names $stem)
  } catch {
    Save-Scene '失敗'
    throw
  } finally {
    [YW]::Unwatch()
    Close-Ymm
    # できた動画が残っているときは消さない。消すのは、途中までのファイルだけ
    $left = @(Get-ChildItem -LiteralPath $work -File -ErrorAction SilentlyContinue | Where-Object { [YW]::Mp4Done($_.FullName) })
    if ($left.Count -eq 0) { Remove-Item -LiteralPath $work -Recurse -Force -ErrorAction SilentlyContinue }
  }
}

# 前に途中で止めたときの作業フォルダに、できあがった動画が残っていたら取り出す
function Restore-Videos {
  foreach ($d in @(Get-ChildItem -LiteralPath $OutDir -Directory | Where-Object { $_.Name -like '作業中_*' })) {
    $v = Get-ChildItem -LiteralPath $d.FullName -File | Where-Object { [YW]::Mp4Done($_.FullName) } | Select-Object -First 1
    if (-not $v) { continue }
    try {
      $r = Save-Videos $d.FullName
      Say "前にできていた動画を取り出しました: $([IO.Path]::GetFileName($r.Path))" 'Green'
      Remove-Item -LiteralPath $d.FullName -Force -ErrorAction SilentlyContinue
      $proj = Join-Path $InDir ($v.BaseName + '.ymmp')
      if ((Test-Path -LiteralPath $proj) -and (Get-Item -LiteralPath $proj).LastWriteTime -lt $v.LastWriteTime) {
        Move-Item -LiteralPath $proj -Destination (Get-Free $DoneDir $v.BaseName '.ymmp')
      }
    } catch { Say "★前の動画を取り出せませんでした($($d.FullName)): $($_.Exception.Message)" 'Yellow' }
  }
}

function Start-All {
  foreach ($d in $InDir, $OutDir, $DoneDir, $LogDir) { [void](New-Item -ItemType Directory -Force -Path $d) }
  [YW]::NoQuickEdit()
  $script:Exe = Find-Exe
  Say '道具の版: 6'
  Say "YMM4: $Exe"

  while (@(Get-Ymm).Count -gt 0) {
    [void](Read-Host 'YMM4が開いています。保存して閉じてから、Enter を押してください')
  }
  Restore-Videos
  $queue = Get-Queue
  if ($queue.Count -eq 0) {
    Say '「1_ここに入れる」フォルダに、YMM4で保存した .ymmp を入れてから、もう一度ダブルクリックしてください。' 'Yellow'
    Start-Process explorer.exe -ArgumentList ('"' + $InDir + '"')
    return
  }
  Say "$($queue.Count) 本を、この順番で動画にします:" 'Cyan'
  $bad = $false
  foreach ($f in $queue) {
    Say ('  ・' + $f.BaseName)
    $missing = @(Get-Missing $f.FullName)
    if ($missing.Count -gt 0) {
      $bad = $true
      Say "    ★見つからない素材が $($missing.Count) 個あります(その画像や音が動画に出ません)" 'Yellow'
      $missing | Select-Object -First 5 | ForEach-Object { Say "      $_" 'Yellow' }
    }
  }
  $drive = [IO.Path]::GetPathRoot($OutDir)
  try {
    $free = (New-Object IO.DriveInfo($drive)).AvailableFreeSpace / 1GB
    if ($free -lt 5 * $queue.Count) { Say ('★{0} の空きが {1:N0} GB しかありません' -f $drive, $free) 'Yellow' }
  } catch { }
  if ($bad -and (Read-Host '素材が見つからないまま進めますか？ (y = 進める / Enter = やめる)') -ne 'y') { return }

  $off = (Read-Host '全部終わったらパソコンの電源を切りますか？ (y = 切る / Enter = 切らない)') -eq 'y'
  Say '始めます。このままパソコンにさわらずに置いておいてください(画面のロックもしない)。' 'Cyan'

  # スリープと画面オフを止める(この窓を閉じると元に戻る)
  [void][YW]::SetThreadExecutionState([uint32]2147483651)
  $tries = @{}; $ok = @(); $ng = @()
  try {
    while ($true) {
      # 途中で足されたプロジェクトも拾う。失敗したものは最後にもう1回だけやり直す
      $next = Get-Queue | Where-Object { [int]$tries[$_.Name] -lt 2 } |
        Sort-Object @{ Expression = { [int]$tries[$_.Name] } }, Name | Select-Object -First 1
      if (-not $next) { break }
      $tries[$next.Name] = 1 + [int]$tries[$next.Name]
      $t0 = Get-Date
      Say "■ $($next.BaseName)" 'Cyan'
      try {
        $r = Export-One $next
        if (-not $r.Done -and $r.Path -like '*.mp4') {
          $tries[$next.Name] = 2
          $ng += "$($next.BaseName): 動画が最後まで書けていないかもしれない。再生して確かめてください"
          Say '  ★動画が最後まで書けていないかもしれません。再生して確かめてください' 'Yellow'
          continue
        }
        Move-Item -LiteralPath $next.FullName -Destination (Get-Free $DoneDir $next.BaseName $next.Extension)
        $line = '{0}: 動画の長さ {1:hh\:mm\:ss} / かかった時間 {2:N0} 分' -f [IO.Path]::GetFileName($r.Path), $r.Time, ((Get-Date) - $t0).TotalMinutes
        $ok += $line
        Say "  できました $line" 'Green'
      } catch {
        $why = $_.Exception.Message
        Say "  ★失敗: $why" 'Red'
        # 出力はしたのに見つからないときは、何時間もかけてやり直さない
        if ($why -like '動画の保存先*') { $tries[$next.Name] = 2 }
        if ([int]$tries[$next.Name] -ge 2) { $ng += "$($next.BaseName): $why" }
      }
    }
  } finally {
    [void][YW]::SetThreadExecutionState([uint32]2147483648)
  }
  Say ''
  Say "終わりました。できた動画 $($ok.Count) 本 / うまくいかなかった動画 $($ng.Count) 本" 'Cyan'
  $ok | ForEach-Object { Say "  ○ $_" 'Green' }
  $ng | ForEach-Object { Say "  × $_" 'Red' }
  if ($off) {
    Say '5分後に電源を切ります。やめるときは、この窓で Ctrl+C のあと shutdown /a と打ってください。' 'Yellow'
    shutdown.exe /s /t 300
  } else {
    Start-Process explorer.exe -ArgumentList ('"' + $OutDir + '"')
  }
}

if (-not $env:YMM4_EXPORT_TEST) {
  try { Start-All } catch {
    Write-Host "★止まりました: $($_.Exception.Message)" -ForegroundColor Red
    try { Add-Content -LiteralPath $Log -Value ($_ | Out-String) -Encoding UTF8 } catch { }
  }
}
