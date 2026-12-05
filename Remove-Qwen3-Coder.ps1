<#
.SYNOPSIS
    Cleanup script for Qwen3-Coder-30B-A3B-Instruct-GGUF
.DESCRIPTION
    Stops llama-server, removes HF cache, llama.cpp cache,
    and stray copies. Safe: never deletes this script itself.
.NOTES
    Run as Administrator:
        powershell -ExecutionPolicy Bypass -File .\Remove-Qwen3-Coder.ps1
#>

# ============================================================
# Configuration
# ============================================================
$ErrorActionPreference = "Continue"

$ModelPattern   = "*Qwen3-Coder*"
$HFCache        = Join-Path $env:USERPROFILE ".cache\huggingface\hub"
$LlamaCacheDirs = @(
    (Join-Path $env:USERPROFILE ".cache\llama.cpp"),
    (Join-Path $env:LOCALAPPDATA "llama.cpp"),
    (Join-Path $env:APPDATA "llama.cpp")
)

# Script's own directory (C:\Dev\Python\lang_python)
$ScriptDir = $null
if ($PSCommandPath) {
    $ScriptDir = Split-Path -Parent $PSCommandPath
} elseif ($MyInvocation.MyCommand.Path) {
    $ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
}
if (-not $ScriptDir) { $ScriptDir = "C:\Dev\Python\lang_python" }

# Path of this script - protected from deletion
$SelfPath = $PSCommandPath
if (-not $SelfPath) { $SelfPath = $MyInvocation.MyCommand.Path }

$LogFile = Join-Path $env:TEMP ("Remove-Qwen3Coder_" + (Get-Date -Format "yyyyMMdd_HHmmss") + ".log")

# Search roots for stray files
$searchRoots = @(
    $ScriptDir,
    $env:USERPROFILE,
    "C:\models",
    "C:\Users\Public",
    "C:\ProgramData"
) | Where-Object { $_ -and (Test-Path -LiteralPath $_) } | Select-Object -Unique

# ============================================================
# Helper functions
# ============================================================
function Write-Log {
    param(
        [string]$Message,
        [string]$Level = "INFO"
    )
    $ts = Get-Date -Format "HH:mm:ss"
    $line = "[$ts] [$Level] $Message"
    $color = "Cyan"
    if ($Level -eq "OK")    { $color = "Green"  }
    if ($Level -eq "WARN")  { $color = "Yellow" }
    if ($Level -eq "ERROR") { $color = "Red"    }
    Write-Host $line -ForegroundColor $color
    try {
        Add-Content -LiteralPath $LogFile -Value $line -Encoding UTF8 -ErrorAction SilentlyContinue
    } catch { }
}

function Remove-PathSafe {
    param([string]$TargetPath)
    if (-not $TargetPath) { return $false }
    if (-not (Test-Path -LiteralPath $TargetPath)) { return $false }
    # Safety: never delete this script
    if ($SelfPath -and ($TargetPath -eq $SelfPath)) {
        Write-Log "SKIP: refusing to delete this script -> $TargetPath" "WARN"
        return $false
    }
    # Safety: never touch Windows folder
    if ($TargetPath -match '^[A-Za-z]:\\Windows(\\|$)') {
        Write-Log "SKIP: system path -> $TargetPath" "WARN"
        return $false
    }
    try {
        Remove-Item -LiteralPath $TargetPath -Recurse -Force -ErrorAction Stop
        Write-Log "Deleted: $TargetPath" "OK"
        return $true
    } catch {
        Write-Log "Failed to delete: $TargetPath => $($_.Exception.Message)" "ERROR"
        return $false
    }
}

function Get-DirSizeGB {
    param([string]$DirPath)
    try {
        $files = @(Get-ChildItem -LiteralPath $DirPath -Recurse -File -Force -ErrorAction SilentlyContinue)
        $sum = 0
        foreach ($f in $files) { $sum += $f.Length }
        return [math]::Round($sum / 1GB, 2)
    } catch {
        return 0
    }
}

# Result tracking
$Report = [ordered]@{
    LlamaServerStopped = 0
    Port8080Freed      = 0
    HFCacheDeleted     = New-Object System.Collections.Generic.List[string]
    LlamaCacheDeleted  = New-Object System.Collections.Generic.List[string]
    ExtraFilesDeleted  = New-Object System.Collections.Generic.List[string]
    Failures           = New-Object System.Collections.Generic.List[string]
}

# ============================================================
# Header
# ============================================================
Clear-Host
Write-Host "============================================================" -ForegroundColor Magenta
Write-Host "  Qwen3-Coder GGUF - Full Cleanup Script" -ForegroundColor Magenta
Write-Host "============================================================" -ForegroundColor Magenta
Write-Host "Script dir : $ScriptDir"
Write-Host "Self path  : $SelfPath"
Write-Host "Log file   : $LogFile"
Write-Host ""

# Admin check
$isAdmin = $false
try {
    $id = [Security.Principal.WindowsIdentity]::GetCurrent()
    $pr = New-Object Security.Principal.WindowsPrincipal($id)
    $isAdmin = $pr.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
} catch { $isAdmin = $false }

if (-not $isAdmin) {
    Write-Log "WARNING: Not running as Administrator. Some operations may fail." "WARN"
} else {
    Write-Log "Running as Administrator." "OK"
}

# ============================================================
# Step 1: Stop llama-server
# ============================================================
Write-Log "Step 1/6: Stopping llama-server processes..." "INFO"
$procs = @(Get-Process -Name "llama-server" -ErrorAction SilentlyContinue)
if ($procs.Count -eq 0) {
    Write-Log "No llama-server process running." "INFO"
} else {
    foreach ($p in $procs) {
        try {
            Stop-Process -Id $p.Id -Force -ErrorAction Stop
            Write-Log "Stopped llama-server PID=$($p.Id)" "OK"
            $Report.LlamaServerStopped = $Report.LlamaServerStopped + 1
        } catch {
            Write-Log "Could not stop PID=$($p.Id): $($_.Exception.Message)" "ERROR"
            $Report.Failures.Add("Stop llama-server PID=$($p.Id)")
        }
    }
}

# ============================================================
# Step 2: Free port 8080
# ============================================================
Write-Log "Step 2/6: Releasing port 8080..." "INFO"
try {
    $conns = @(Get-NetTCPConnection -LocalPort 8080 -State Listen -ErrorAction SilentlyContinue)
    if ($conns.Count -eq 0) {
        Write-Log "Port 8080 is already free." "INFO"
    } else {
        foreach ($c in $conns) {
            try {
                $ownerPid = $c.OwningProcess
                $procName = "unknown"
                $proc = Get-Process -Id $ownerPid -ErrorAction SilentlyContinue
                if ($proc) { $procName = $proc.ProcessName }
                Write-Log "Port 8080 held by PID=$ownerPid ($procName), killing..." "WARN"
                Stop-Process -Id $ownerPid -Force -ErrorAction Stop
                $Report.Port8080Freed = $Report.Port8080Freed + 1
            } catch {
                Write-Log "Failed to kill PID=$($c.OwningProcess): $($_.Exception.Message)" "ERROR"
                $Report.Failures.Add("Free port 8080 PID=$($c.OwningProcess)")
            }
        }
    }
} catch {
    Write-Log "Port 8080 check skipped: $($_.Exception.Message)" "WARN"
}

Start-Sleep -Seconds 2

# ============================================================
# Step 3: Remove Qwen3-Coder from HF cache
# ============================================================
Write-Log "Step 3/6: Removing Qwen3-Coder from HF cache..." "INFO"
if (-not (Test-Path -LiteralPath $HFCache)) {
    Write-Log "HF cache directory not present: $HFCache" "WARN"
} else {
    $targets = @(Get-ChildItem -LiteralPath $HFCache -Directory -Force -ErrorAction SilentlyContinue |
                 Where-Object { $_.Name -like $ModelPattern })
    if ($targets.Count -eq 0) {
        Write-Log "No Qwen3-Coder folder found in HF cache." "INFO"
    } else {
        foreach ($dir in $targets) {
            $sizeGB = Get-DirSizeGB -DirPath $dir.FullName
            Write-Log "Found HF cache: $($dir.Name) ($sizeGB GB)" "INFO"
            if (Remove-PathSafe -TargetPath $dir.FullName) {
                $Report.HFCacheDeleted.Add("$($dir.Name) ($sizeGB GB)")
            } else {
                $Report.Failures.Add("HF cache: $($dir.Name)")
            }
        }
    }
}

# ============================================================
# Step 4: Clean llama.cpp cache dirs
# ============================================================
Write-Log "Step 4/6: Cleaning llama.cpp cache dirs (model-agnostic)..." "INFO"
$llamaCacheFound = 0
foreach ($cachePath in $LlamaCacheDirs) {
    if (Test-Path -LiteralPath $cachePath) {
        $llamaCacheFound = $llamaCacheFound + 1
        Write-Log "Found llama.cpp cache: $cachePath - deleting ALL contents." "WARN"
        if (Remove-PathSafe -TargetPath $cachePath) {
            $Report.LlamaCacheDeleted.Add($cachePath)
        } else {
            $Report.Failures.Add("llama.cpp cache: $cachePath")
        }
    }
}
if ($llamaCacheFound -eq 0) {
    Write-Log "No llama.cpp cache directories present." "INFO"
}

# ============================================================
# Step 5: Search for stray Qwen3-Coder files
# ============================================================
Write-Log "Step 5/6: Searching for stray Qwen3-Coder files..." "INFO"

$foundPaths = New-Object System.Collections.Generic.List[string]

foreach ($root in $searchRoots) {
    Write-Log "Scanning: $root" "INFO"
    try {
        $items = @(Get-ChildItem -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue |
                   Where-Object { $_.Name -like $ModelPattern })
        foreach ($item in $items) {
            # Protect this script and any .ps1 file
            if ($SelfPath -and ($item.FullName -eq $SelfPath)) { continue }
            if ($item.Extension -eq ".ps1") {
                Write-Log "SKIP .ps1 file: $($item.FullName)" "INFO"
                continue
            }
            if (-not $foundPaths.Contains($item.FullName)) {
                $foundPaths.Add($item.FullName)
                Write-Log "Found: $($item.FullName)" "WARN"
            }
        }
    } catch {
        Write-Log "Scan skipped $root => $($_.Exception.Message)" "WARN"
    }
}

if ($foundPaths.Count -eq 0) {
    Write-Log "No stray Qwen3-Coder files found." "INFO"
} else {
    Write-Log "$($foundPaths.Count) stray path(s) found - deleting..." "INFO"
    foreach ($p in $foundPaths) {
        if (Remove-PathSafe -TargetPath $p) {
            $Report.ExtraFilesDeleted.Add($p)
        } else {
            $Report.Failures.Add("Stray: $p")
        }
    }
}

# ============================================================
# Step 6: Verify + report
# ============================================================
Write-Log "Step 6/6: Verifying..." "INFO"

$stillThere = @()
if (Test-Path -LiteralPath $HFCache) {
    $stillThere = @(Get-ChildItem -LiteralPath $HFCache -Directory -Force -ErrorAction SilentlyContinue |
                    Where-Object { $_.Name -like $ModelPattern })
}
if ($stillThere.Count -gt 0) {
    foreach ($v in $stillThere) {
        Write-Log "Still present in HF cache: $($v.Name)" "ERROR"
        $Report.Failures.Add("Verify HF cache: $($v.Name)")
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
foreach ($x in $Report.HFCacheDeleted) { Write-Host "    * $x" -ForegroundColor Green }

Write-Host ("llama.cpp cache dirs deleted   : {0}" -f $Report.LlamaCacheDeleted.Count) -ForegroundColor Green
foreach ($x in $Report.LlamaCacheDeleted) { Write-Host "    * $x" -ForegroundColor Green }

Write-Host ("Stray model paths deleted      : {0}" -f $Report.ExtraFilesDeleted.Count) -ForegroundColor Green
foreach ($x in $Report.ExtraFilesDeleted) { Write-Host "    * $x" -ForegroundColor Green }

if ($Report.Failures.Count -gt 0) {
    Write-Host ("Failures                       : {0}" -f $Report.Failures.Count) -ForegroundColor Red
    foreach ($x in $Report.Failures) { Write-Host "    X $x" -ForegroundColor Red }
    Write-Host ""
    Write-Host "Some deletions failed. See log: $LogFile" -ForegroundColor Yellow
    exit 1
} else {
    Write-Host ""
    Write-Host "All steps completed successfully." -ForegroundColor Green
    Write-Host "Log: $LogFile" -ForegroundColor Cyan
    exit 0
}