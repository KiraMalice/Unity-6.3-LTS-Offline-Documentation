---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SubsystemManager-beforeReloadSubsystems.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SubsystemManager-beforeReloadSubsystems.html"
source_sha256: e4c04ba68611525deca770cd2778232c15bf1655ebc5d028ab2e433bd5297e63
---

# [SubsystemManager](SubsystemManager.md).beforeReloadSubsystems

## Declaration

```csharp

```

### Description

Called from [SubsystemManager](SubsystemManager.md) before reloading all XR SDK Provider packaged subsystems.

When the Editor starts or when packages are installed or removed, the [SubsystemManager](SubsystemManager.md) searches the packages and loads all XR SDK packages that it finds. Handling this event allows you to do work you might need after the subsystem manager loads and initializes new subsystem descriptors.  
  
Additional resources: [SubsystemManager](SubsystemManager.md), SubsystemDescriptor.
