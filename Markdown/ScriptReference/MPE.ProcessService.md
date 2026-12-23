---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MPE.ProcessService.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MPE.ProcessService.html"
source_sha256: 10dee1f5bf2a129bb86886d063e0962fbb00fa5d7fb50e45e989d6131ec23920
---

# ProcessService

class in
UnityEditor.MPE

## Declaration

```csharp

```

### Description

\*This is an experimental feature.\* The ProcessService allows you to start slave instance of UnityEditor, opened to the same Project as the master instance, with a specific [RoleProviderAttribute](MPE.RoleProviderAttribute.md).

The Standalone Profiler workflow uses this technology.

### Static Properties

| Property | Description |
| --- | --- |
| [level](MPE.ProcessService-level.md) | The ProcessLevel of the running instance of UnityEditor. |
| [roleName](MPE.ProcessService-roleName.md) | The role name of the running UnityEditor process. For more information about how to register handlers for a specific process role, see RoleProviderAttribute. For a UnityEditor process of ProcessLevel Master, the roleName is always empty. |

### Static Methods

| Method | Description |
| --- | --- |
| [DisableProfileConnection](MPE.ProcessService.DisableProfileConnection.md) | Closes the Profiler connection. |
| [EnableProfileConnection](MPE.ProcessService.EnableProfileConnection.md) | Enables a connection to the Profiler. The standalone Profiler uses this method. |
| [GetProcessState](MPE.ProcessService.GetProcessState.md) | Gets the ProcessState of a given instance of UnityEditor. |
| [HasCapability](MPE.ProcessService.HasCapability.md) | Checks whether the current process has a given capability. |
| [IsChannelServiceStarted](MPE.ProcessService.IsChannelServiceStarted.md) | Checks whether the ChannelService is already started. |
| [Launch](MPE.ProcessService.Launch.md) | Launches a secondary instance of UnityEditor on the same project as the master instance. |
| [ReadParameter](MPE.ProcessService.ReadParameter.md) | A utility function to read command line arguments passed to the current process. |
| [Terminate](MPE.ProcessService.Terminate.md) | Terminates an editor process. |

### Events

| Event | Description |
| --- | --- |
| [ProcessExitedEvent](MPE.ProcessService.ProcessExitedEvent.md) | An event triggered in a master instance of UnityEditor when you start a slave instance with ProcessService.Launch exit. |
| [SlaveProcessExitedEvent](MPE.ProcessService.SlaveProcessExitedEvent.md) | An event triggered in a master instance of UnityEditor when you start a slave instance with ProcessService.LaunchSlave exit. |
