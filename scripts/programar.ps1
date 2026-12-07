# Programa la publicación automática de Vice Reactions: 1 short aprobado a las 12:00 y otro a las 19:00.
# Uso:    powershell -ExecutionPolicy Bypass -File scripts\programar.ps1
# Quitar: powershell -ExecutionPolicy Bypass -File scripts\programar.ps1 -Quitar
param([switch]$Quitar)

$root = Split-Path -Parent $PSScriptRoot
$names = @("Vice Reactions 12h", "Vice Reactions 19h")

if ($Quitar) {
    foreach ($n in $names) { Unregister-ScheduledTask -TaskName $n -Confirm:$false -ErrorAction SilentlyContinue }
    Write-Host "[ok] Tareas eliminadas"
    return
}

# pythonw.exe: sin ventana de consola (no salta en medio de una partida). Todo queda en logs\publicar.log.
$py = Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\pythonw.exe"
if (-not (Test-Path $py)) { $py = Join-Path $env:LOCALAPPDATA "Programs\Python\Python312\python.exe" }
if (-not (Test-Path $py)) { throw "No encuentro Python en $py" }
$action = New-ScheduledTaskAction -Execute $py -WorkingDirectory $root `
    -Argument "-I -W ignore `"$root\scripts\publish.py`" run --log"
# WakeToRun: despierta el PC si está en suspensión. StartWhenAvailable: si estaba apagado, publica al encenderlo.
$settings = New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -AllowStartIfOnBatteries `
    -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 2) -MultipleInstances IgnoreNew

foreach ($h in 12, 19) {
    $trigger = New-ScheduledTaskTrigger -Daily -At ("{0}:00" -f $h)
    Register-ScheduledTask -TaskName "Vice Reactions ${h}h" -Action $action -Trigger $trigger -Settings $settings `
        -Description "Publica 1 short aprobado de creadores/*/cola en YouTube, Instagram y Facebook (TikTok: pack semanal)" -Force | Out-Null
    Write-Host "[ok] Tarea 'Vice Reactions ${h}h' a las ${h}:00 (registro en logs\publicar.log)"
}
