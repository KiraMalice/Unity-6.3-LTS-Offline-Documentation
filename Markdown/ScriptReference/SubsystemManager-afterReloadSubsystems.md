---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SubsystemManager-afterReloadSubsystems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SubsystemManager-afterReloadSubsystems.html"
source_sha256: a4cbdb4b6e950bfe12dbf855ad15a94c50513aa965680e47621976508bbb542c
---

# [SubsystemManager](SubsystemManager.md).afterReloadSubsystems

## Declaration

```csharp

```

### Description

Called from [SubsystemManager](SubsystemManager.md) when it has completed reloading all XR SDK Provider packaged subsystems.

When the Editor starts or when packages are installed or removed, the [SubsystemManager](SubsystemManager.md) searches the packages and loads all XR SDK packages that it finds. Handling this event allows you to do work you might need after the subsystem manager loads and initializes new subsystem descriptors.  
  
Additional resources: [SubsystemManager](SubsystemManager.md), SubsystemDescriptor.
