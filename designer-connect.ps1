param([Parameter(Mandatory)][string]$ControllerIp)

$ErrorActionPreference = 'Stop'
$target = [ipaddress]::Parse($ControllerIp)
$probe = [System.Net.NetworkInformation.Ping]::new()

function Test-Controller {
    try { return $probe.Send($target, 900).Status -eq 'Success' }
    catch { return $false }
}

function Test-Subnet($address, [int]$prefix) {
    $local = ([ipaddress]$address).GetAddressBytes()
    $remote = $target.GetAddressBytes()
    for ($i = 0; $i -lt $prefix; $i++) {
        $byte = [int][Math]::Floor($i / 8)
        $mask = 128 -shr ($i % 8)
        if (($local[$byte] -band $mask) -ne ($remote[$byte] -band $mask)) { return $false }
    }
    return $true
}

try {
    if (Get-NetIPAddress -AddressFamily IPv4 -IPAddress $ControllerIp -ErrorAction SilentlyContinue) {
        throw 'This IP address belongs to this PC. Enter the address shown on the controller.'
    }
    if (Test-Controller) {
        Write-Output "Controller $target replied over LAN."
        exit 0
    }
    $adapters = @(Get-NetAdapter -Physical | Where-Object Status -eq 'Up')
    if (!$adapters.Count) { throw 'No active network adapter. Connect the LAN cable and check the link lights, then retry.' }
    $addresses = @(Get-NetIPAddress -AddressFamily IPv4 | Where-Object {
        $_.InterfaceIndex -in $adapters.ifIndex -and $_.AddressState -eq 'Preferred'
    })
    $onSubnet = $addresses | Where-Object { Test-Subnet $_.IPAddress $_.PrefixLength }
    if (!$onSubnet) {
        $wired = @($adapters | Where-Object { $_.MediaType -eq '802.3' })
        if ($wired.Count -eq 1) {
            $adapter = $wired[0]
        } elseif ($adapters.Count -eq 1) {
            $adapter = $adapters[0]
        } else {
            throw 'Windows sees several active adapters. Leave the controller LAN connection active and disconnect the other network links, then retry.'
        }
        $index = [int]$adapter.ifIndex
        $bytes = $target.GetAddressBytes()
        $subnet = $bytes[0..2] -join '.'
        $used = @(Get-NetIPAddress -AddressFamily IPv4 | Select-Object -ExpandProperty IPAddress)
        $aliasIp = 250..240 | ForEach-Object { "$subnet.$_" } | Where-Object {
            $_ -ne $ControllerIp -and $_ -notin $used
        } | Select-Object -First 1
        if (!$aliasIp) { throw 'No temporary address is available in the controller subnet.' }
        $configure = @"
netsh interface ipv4 set interface $index dhcpstaticipcoexistence=enabled store=active
if (`$LASTEXITCODE -ne 0) { exit 1 }
netsh interface ipv4 add address $index $aliasIp 255.255.255.0 store=active
exit `$LASTEXITCODE
"@
        $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($configure))
        try {
            $process = Start-Process powershell.exe -Verb RunAs -WindowStyle Hidden -Wait -PassThru -ArgumentList '-NoProfile', '-EncodedCommand', $encoded
        } catch {
            throw 'Windows administrator approval is needed to add the temporary IP. Accept the Windows prompt and retry.'
        }
        if ($process.ExitCode -ne 0) { throw 'Windows could not add the temporary IP. Check administrator permissions and retry.' }
        $local = Get-NetIPAddress -InterfaceIndex $index -IPAddress $aliasIp
        for ($attempt = 0; $local.AddressState -eq 'Tentative' -and $attempt -lt 8; $attempt++) {
            Start-Sleep -Milliseconds 250
            $local = Get-NetIPAddress -InterfaceIndex $index -IPAddress $aliasIp
        }
        if ($local.AddressState -ne 'Preferred') {
            $remove = "netsh interface ipv4 delete address $index $aliasIp store=active"
            $encoded = [Convert]::ToBase64String([Text.Encoding]::Unicode.GetBytes($remove))
            Start-Process powershell.exe -Verb RunAs -WindowStyle Hidden -Wait -ArgumentList '-NoProfile', '-EncodedCommand', $encoded
            throw "Windows could not use $aliasIp on $($adapter.Name). Check for an IP address conflict and retry."
        }
        if (Test-Controller) {
            Write-Output "Controller $target replied over LAN using temporary PC address $aliasIp."
            exit 0
        }
    }
    if (Test-Controller) {
        Write-Output "Controller $target replied over LAN."
        exit 0
    }
    throw "No reply from controller $target. Check its displayed IP, power, and LAN cable, then retry."
} catch {
    Write-Output $_.Exception.Message
    exit 1
}
