# Narrow Task Scheduler adapter. Requests are JSON data, never script text.
$ErrorActionPreference = 'Stop'
$stage = 'request'
[Console]::InputEncoding = New-Object Text.UTF8Encoding($false)
[Console]::OutputEncoding = New-Object Text.UTF8Encoding($false)
try {
    $request = [Console]::In.ReadToEnd() | ConvertFrom-Json
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
    function Resolve-Sid([string]$Account) {
        if ($Account -match '^S-1-') { return ([Security.Principal.SecurityIdentifier]::new($Account)).Value }
        return ([Security.Principal.NTAccount]::new($Account)).Translate([Security.Principal.SecurityIdentifier]).Value
    }
    if ($request.operation -eq 'identity') {
        @{sid=$identity.User.Value;name=$identity.Name} | ConvertTo-Json -Compress
        exit 0
    }
    $stage = 'create-service'
    $service = New-Object -ComObject 'Schedule.Service'
    $stage = 'connect'
    $service.Connect()
    $stage = 'root-folder'
    $folder = $service.GetFolder('\')
    $rows = @()
    foreach ($item in $request.tasks) {
        $stage = 'task-' + $request.operation
        if ($item.name -notmatch '^CK3Chronicle-[a-f0-9]{20}-(handler|observer|watcher)$') { throw 'Invalid owned task name' }
        $task = $null
        try { $task = $folder.GetTask($item.name) }
        catch { if ($_.Exception.HResult -ne -2147024894) { throw } }
        if ($task) {
            if ($task.Definition.RegistrationInfo.URI -ne $item.uri) {
                # On this host RegisterTask replaces the supplied URN with the
                # root task path. Accept that normalization only when the saved
                # description and complete executable action still match.
                if ($task.Definition.RegistrationInfo.URI -ne ('\' + $item.name)) { throw "Task ownership differs: $($item.name)" }
                $expected = $service.NewTask(0)
                $expected.XmlText = [string]$item.xml
                if ($task.Definition.RegistrationInfo.Description -cne $expected.RegistrationInfo.Description -or
                    $task.Definition.Actions.Count -ne 1 -or $expected.Actions.Count -ne 1) { throw "Task ownership differs: $($item.name)" }
                $actualAction = $task.Definition.Actions.Item(1)
                $expectedAction = $expected.Actions.Item(1)
                if ($actualAction.Type -ne 0 -or $expectedAction.Type -ne 0 -or
                    $actualAction.Path -cne $expectedAction.Path -or
                    $actualAction.Arguments -cne $expectedAction.Arguments -or
                    $actualAction.WorkingDirectory -cne $expectedAction.WorkingDirectory) { throw "Task action ownership differs: $($item.name)" }
            }
            # Scheduler normalizes a supplied SID to an account name on this host.
            if ((Resolve-Sid $task.Definition.Principal.UserId) -ne $identity.User.Value) { throw 'Task principal differs from current account' }
        }
        switch ($request.operation) {
            'inspect' { }
            'register' {
                if ($task) { throw 'Task already exists; use update after maintenance' }
                $task = $folder.RegisterTask($item.name, $item.xml, 2, $identity.User.Value, $null, 3, $null)
            }
            'update' {
                if (-not $task) { throw 'Expected registered task is missing' }
                if ($task.State -eq 4 -or $task.GetInstances(0).Count) { throw 'Task is still running; maintenance incomplete' }
                $task = $folder.RegisterTask($item.name, $item.xml, 4, $identity.User.Value, $null, 3, $null)
            }
            'enable-task' { if (-not $task) { throw 'Task missing' }; $task.Enabled = $true }
            'disable-task' { if ($task) { $task.Enabled = $false } }
            'trigger' {
                if (-not $task) { throw 'Task missing' }
                $definition = $task.Definition
                foreach ($trigger in $definition.Triggers) { $trigger.Enabled = [bool]$request.enabled }
                $task = $folder.RegisterTaskDefinition($item.name, $definition, 4, $identity.User.Value, $null, 3, $null)
            }
            'run' { if (-not $task) { throw 'Task missing' }; $null = $task.Run($null) }
            'remove' {
                if ($task) {
                    if ($task.Enabled -or $task.State -eq 4 -or $task.GetInstances(0).Count) { throw 'Task not quiescent and disabled' }
                    $folder.DeleteTask($item.name, 0); $task = $null
                }
            }
            default { throw 'Unsupported Scheduler operation' }
        }
        if ($task) {
            $rows += @{name=$item.name;state=[int]$task.State;enabled=[bool]$task.Enabled;
                last_result=$task.LastTaskResult;last_run=$task.LastRunTime.ToString('o');
                instances=$task.GetInstances(0).Count;xml=$task.Xml}
        } else { $rows += @{name=$item.name;state='absent';instances=0;enabled=$false} }
    }
    @{tasks=$rows} | ConvertTo-Json -Depth 8 -Compress
} catch {
    @{error=$_.Exception.Message;hresult=$_.Exception.HResult;operation=$request.operation;
        stage=$stage;account=$identity.Name;sid=$identity.User.Value;
        guidance='Run startup controls in the Windows account that owns this installation. Scheduler access and component health are separate observations.'} | ConvertTo-Json -Compress
    exit 1
}
