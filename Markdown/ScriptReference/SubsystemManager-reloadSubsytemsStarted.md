---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SubsystemManager-reloadSubsytemsStarted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SubsystemManager-reloadSubsytemsStarted.html"
source_sha256: 3f85960d0795c95c57bdc460f6da7ca7bd7c4dacfdf6fe49daeeb2c56af76cc9
---

# [SubsystemManager](SubsystemManager.md).reloadSubsytemsStarted

## Declaration

```csharp

```

### Description

Called from [SubsystemManager](SubsystemManager.md) before reloading all XR SDK Provider packaged subsystems.

When the Editor starts or when packages are installed or removed, the [SubsystemManager](SubsystemManager.md) searches the packages and loads all XR SDK packages that it finds. Handling this event allows the user to do work they may need prior to the subsystem manager cleaning up any current subsystem descriptors.  
  
Additional resources: [SubsystemManager](SubsystemManager.md), SubsystemDescriptor.  
  
\*Note:\* This is deprecated, use beforeReloadSubsystems instead.
