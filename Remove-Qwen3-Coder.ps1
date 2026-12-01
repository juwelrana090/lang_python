<#
.SYNOPSIS
    Qwen3-Coder-30B-A3B-Instruct-GGUF মডেলের সব ফাইল, cache ও metadata মুছে ফেলে।
.NOTES
    - Administrator PowerShell-এ চালাও।
    - Execution Policy bypass করে চালাতে:
        powershell -ExecutionPolicy Bypass -File .\Remove-Qwen3-Coder.ps1
#>

# ============================================================
#  কনফিগারেশন
# ============================================================
$ModelPattern   = "*Qwen3-Coder*"
$HFCache        = "$env:USERPROFILE\.cache\huggingface\hub"
$LlamaCacheDirs = @(
    "$env:USERPROFILE\.cache\llama.cpp",
    "$env:LOCALAPPDATA\llama.cpp",
    "$env:APPDATA\llama.cpp"
)
$SearchRoot     = "C:\"
$LogFile        = Join-Path $env:TEMP ("Remove-Qwen3Coder_{0:yyyyMMdd_HHmmss}.log" -f (Get-Date))

# ============================================================
#  হেল্পার ফাংশন
# ============================================================
function Write-Log {
    param([string]$Message, [string]$Level = "INFO")
    $line = "[{0}] [{1}] {2}" -f (Get-Date -Format "HH:mm:ss"), $Level, $Message
    $color = switch ($Level) {
        "OK"    { "Green" }
        "WARN"  { "Yellow" }
        "ERROR" { "Red" }
        default { "Cyan" }
    }
    Write-Host $line -ForegroundColor $color
    Add-Content -Path $LogFile -Value $line -Encoding UTF8
}

function Remove-PathSafe {
    param([string]$Path)
    if (-not (Test-Path -LiteralPath $Path)) { return $false }
    try {
        Remove-Item -LiteralPath $Path -Recurse -Force -ErrorAction Stop
        Write-Log "Deleted: $Path" "OK"
        return $true
    } catch {
        Write-Log "Failed to delete: $Path => $($_.Exception.Message)" "ERROR"
        return $false
    }
}

$Report = [ordered]@{
    LlamaServerStopped = 0
    Port8080Freed      = 0
    HFCacheDeleted     = @()
    LlamaCacheDeleted  = @()
    ExtraFilesDeleted  = @()
    Failures           = @()
}

# ============================================================
#  হেডার
# ============================================================
Clear-Host
Write-Host "============================================================" -ForegroundColor Magenta
Write-Host "  Qwen3-Coder GGUF — Full Cleanup Script" -ForegroundColor Magenta
Write-Host "============================================================" -ForegroundColor Magenta
Write-Host "Log: $LogFile"
Write-Host ""

# Admin check
$isAdmin = ([Security.Principal.WindowsPrincipal] `
    [Security.Principal.WindowsIdentity]::GetCurrent()
).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Log "Administrator privilege is NOT enabled. Some operations may fail." "WARN"
}

# ============================================================
#  ১) llama-server বন্ধ করা
# ============================================================
Write-Log "Step 1/6: Stopping llama-server processes..." "INFO"
$procs = Get-Process -Name "llama-server","llama-server.exe" -ErrorAction SilentlyContinue
if ($procs) {
    foreach ($p in $procs) {
        try {
            Stop-Process -Id $p.Id -Force -ErrorAction Stop
            Write-Log "Stopped llama-server PID=$($p.Id)" "OK"
            $Report.LlamaServerStopped++
        } catch {
            Write-Log "Could not stop PID=$($p.Id): $($_.Exception.Message)" "ERROR"
            $Report.Failures += "Stop llama-server PID=$($p.Id)"
        }
    }
} else {
    Write-Log "No llama-server process running." "INFO"
}

# ============================================================
#  ২) Port 8080 মুক্ত করা
# ============================================================
Write-Log "Step 2/6: Releasing port 8080..." "INFO"
try {
    $conns = Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue
    if ($conns) {
        foreach ($c in $conns) {
            try {
                $ownerPid = $c.OwningProcess
                $procName = (Get-Process -Id $ownerPid -ErrorAction SilentlyContinue).ProcessName
                Write-Log "Port 8080 held by PID=$ownerPid ($procName), killing..." "WARN"
                Stop-Process -Id $ownerPid -Force -ErrorAction Stop
                $Report.Port8080Freed++
            } catch {
                Write-Log "Failed to kill PID=$($c.OwningProcess): $($_.Exception.Message)" "ERROR"
                $Report.Failures += "Free port 8080 PID=$($c.OwningProcess)"
            }
        }
    } else {
        Write-Log "Port 8080 already free." "INFO"
    }
} catch {
    Write-Log "Port 8080 check skipped: $($_.Exception.Message)" "WARN"
}

Start-Sleep -Seconds 2

# ============================================================
#  ৩) Hugging Face cache — শুধু Qwen3-Coder
# ============================================================
Write-Log "Step 3/6: Removing Qwen3-Coder from HF cache..." "INFO"
if (Test-Path $HFCache) {
    $targets = Get-ChildItem -LiteralPath $HFCache -Directory -Force -ErrorAction SilentlyContinue |
               Where-Object { $_.Name -like $ModelPattern }

    if ($targets) {
        foreach ($dir in $targets) {
            $sizeGB = [math]::Round(
                ((Get-ChildItem -LiteralPath $dir.FullName -Recurse -File -Force -ErrorAction SilentlyContinue |
                  Measure-Object Length -Sum).Sum) / 1GB, 2
            )
            Write-Log "Found HF cache: $($dir.Name) ($sizeGB GB)" "INFO"
            if (Remove-PathSafe -Path $dir.FullName) {
                $Report.HFCacheDeleted += "$($dir.Name) ($sizeGB GB)"
            } else {
                $Report.Failures += "HF cache: $($dir.Name)"
            }
        }
    } else {
        Write-Log "No Qwen3-Coder folder found in HF cache." "INFO"
    }
} else {
    Write-Log "HF cache directory not present: $HFCache" "WARN"
}

# ============================================================
#  ৪) llama.cpp cache directories
# ============================================================
Write-Log "Step 4/6: Cleaning llama.cpp cache dirs (model-agnostic)..." "INFO"
foreach ($path in $LlamaCacheDirs) {
    if (Test-Path -LiteralPath $path) {
        Write-Log "Found llama.cpp cache: $path — deleting ALL contents (not only Qwen)." "WARN"
        if (Remove-PathSafe -Path $path) {
            $Report.LlamaCacheDeleted += $path
        } else {
            $Report.Failures += "llama.cpp cache: $path"
        }
    }
}
if ($Report.LlamaCacheDeleted.Count -eq 0 -and ($LlamaCacheDirs | Where-Object { Test-Path $_ }).Count -eq 0) {
    Write-Log "No llama.cpp cache directories present." "INFO"
}

# ============================================================
#  ৫) C: ড্রাইভে অতিরিক্ত কপি খোঁজা
# ============================================================
Write-Log "Step 5/6: Searching C:\ for stray Qwen3-Coder files (this can take a while)..." "INFO"

$searchRoots = @(
    "$env:USERPROFILE",
    "$env:LOCALAPPDATA",
    "$env:APPDATA",
    "$env:TEMP",
    "C:\models",
    "C:\Users\Public",
    "C:\ProgramData"
) | Where-Object { Test-Path $_ }

$foundPaths = New-Object System.Collections.Generic.List[string]

foreach ($root in $searchRoots) {
    Write-Log "Scanning: $root" "INFO"
    try {
        Get-ChildItem -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue |
            Where-Object { $_.Name -like $ModelPattern } |
            ForEach-Object {
                if (-not $foundPaths.Contains($_.FullName)) {
                    $foundPaths.Add($_.FullName)
                    Write-Log "Found: $($_.FullName)" "WARN"
                }
            }
    } catch {
        Write-Log "Scan skipped $root => $($_.Exception.Message)" "WARN"
    }
}

# (Optional) deep C:\ scan if user wants — disabled by default for speed
# Uncomment to enable:
# Get-ChildItem C:\ -Recurse -Force -ErrorAction SilentlyContinue |
#     Where-Object { $_.Name -like $ModelPattern } |
#     ForEach-Object { if (-not $foundPaths.Contains($_.FullName)) { $foundPaths.Add($_.FullName) } }

if ($foundPaths.Count -eq 0) {
    Write-Log "No stray Qwen3-Coder files found in common locations." "INFO"
} else {
    Write-Log "$($foundPaths.Count) path(s) found — deleting..." "INFO"
    foreach ($p in $foundPaths) {
        # Skip system-protected locations
        if ($p -match '^\w:\\Windows\\' -or $p -match '\\System Volume Information\\') {
            Write-Log "Skipping system-protected path: $p" "WARN"
            continue
        }
        if (Remove-PathSafe -Path $p) {
            $Report.ExtraFilesDeleted += $p
        } else {
            $Report.Failures += "Stray: $p"
        }
    }
}

# ============================================================
#  ৬) যাচাই + রিপোর্ট
# ============================================================
Write-Log "Step 6/6: Verifying..." "INFO"

$verify = @()
if (Test-Path $HFCache) {
    $verify = Get-ChildItem -LiteralPath $HFCache -Directory -Force -ErrorAction SilentlyContinue |
              Where-Object { $_.Name -like $ModelPattern }
}
if ($verify) {
    foreach ($v in $verify) {
        Write-Log "Still present in HF cache: $($v.Name)" "ERROR"
        $Report.Failures += "Verify HF cache: $($v.Name)"
    }
} else {
    Write-Log "Verification OK: Qwen3-Coder not present in HF cache." "OK"
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Magenta
Write-Host "  RESULT REPORT" -ForegroundColor Magenta
Write-Host "============================================================" -ForegroundColor Magenta

Write-Host ("llama-server processes stopped : {0}" -f $Report.LlamaServerStopped) -ForegroundColor Green
Write-Host ("Port 8080 listeners killed     : {0}" -f $Report.Port8080Freed)      -ForegroundColor Green
Write-Host ("HF cache folders deleted       : {0}" -f $Report.HFCacheDeleted.Count) -ForegroundColor Green
foreach ($x in $Report.HFCacheDeleted) { Write-Host "    • $x" -ForegroundColor Green }

Write-Host ("llama.cpp cache dirs deleted   : {0}" -f $Report.LlamaCacheDeleted.Count) -ForegroundColor Green
foreach ($x in $Report.LlamaCacheDeleted) { Write-Host "    • $x" -ForegroundColor Green }

Write-Host ("Stray model paths deleted      : {0}" -f $Report.ExtraFilesDeleted.Count) -ForegroundColor Green
foreach ($x in $Report.ExtraFilesDeleted) { Write-Host "    • $x" -ForegroundColor Green }

if ($Report.Failures.Count -gt 0) {
    Write-Host ("Failures                       : {0}" -f $Report.Failures.Count) -ForegroundColor Red
    foreach ($x in $Report.Failures) { Write-Host "    ✗ $x" -ForegroundColor Red }
    Write-Host ""
    Write-Host "কিছু deletion ব্যর্থ হয়েছে — log দেখো: $LogFile" -ForegroundColor Yellow
    exit 1
} else {
    Write-Host ""
    Write-Host "সব ধাপ সফলভাবে সম্পন্ন হয়েছে ✅" -ForegroundColor Green
    Write-Host "Log: $LogFile" -ForegroundColor Cyan
    exit 0
}