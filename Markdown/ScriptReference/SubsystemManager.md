---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SubsystemManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SubsystemManager.html"
source_sha256: a132325d390f75e00841aabd2d491b99358eae11a659a545291a3f1f8cc4c666
---

# SubsystemManager

class in
UnityEngine

/

Implemented in:[UnityEngine.SubsystemsModule](UnityEngine.SubsystemsModule.md)

## Declaration

```csharp

```

### Description

Gives access to subsystems which provide additional functionality through plugins.

Provides the ability to query for SubsystemDescriptors which enumerate features. Given an SubsystemDescriptor, you can create an Subsystem to utilize the subsystem.

### Static Methods

| Method | Description |
| --- | --- |
| [GetAllSubsystemDescriptors](SubsystemManager.GetAllSubsystemDescriptors.md) | Gets all of the currently known subsystem descriptors regardless of specific subsystem type. |
| [GetSubsystemDescriptors](SubsystemManager.GetSubsystemDescriptors.md) | Returns a list of SubsystemDescriptors which describe additional functionality that can be enabled. |
| [GetSubsystems](SubsystemManager.GetSubsystems.md) | Returns active Subsystems of a specific instance type. |

### Events

| Event | Description |
| --- | --- |
| [afterReloadSubsystems](SubsystemManager-afterReloadSubsystems.md) | Called from SubsystemManager when it has completed reloading all XR SDK Provider packaged subsystems. |
| [beforeReloadSubsystems](SubsystemManager-beforeReloadSubsystems.md) | Called from SubsystemManager before reloading all XR SDK Provider packaged subsystems. |
| [reloadSubsytemsCompleted](SubsystemManager-reloadSubsytemsCompleted.md) | Called from SubsystemManager when it has completed reloading all XR SDK Provider packaged subsystems. |
| [reloadSubsytemsStarted](SubsystemManager-reloadSubsytemsStarted.md) | Called from SubsystemManager before reloading all XR SDK Provider packaged subsystems. |
