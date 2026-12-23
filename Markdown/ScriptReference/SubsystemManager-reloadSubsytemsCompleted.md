---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SubsystemManager-reloadSubsytemsCompleted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SubsystemManager-reloadSubsytemsCompleted.html"
source_sha256: 3af6d8dca8d72e2b0676d3ea1e59b238b835d842bd5f291d5785f4e769c04bd9
---

# [SubsystemManager](SubsystemManager.md).reloadSubsytemsCompleted

## Declaration

```csharp

```

### Description

Called from [SubsystemManager](SubsystemManager.md) when it has completed reloading all XR SDK Provider packaged subsystems.

When the Editor starts or when packages are installed or removed, the [SubsystemManager](SubsystemManager.md) searches the packages and loads all XR SDK packages that it finds. Handling this event allows the user to do work they may need after the subsystem manager loads and initializes new subsystem descriptors.  
  
Additional resources: [SubsystemManager](SubsystemManager.md), SubsystemDescriptor.  
  
\*Note:\* This is deprecated, use afterReloadSubsystems instead.
