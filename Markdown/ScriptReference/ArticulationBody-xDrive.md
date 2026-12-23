---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-xDrive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-xDrive.html"
source_sha256: 2b2317d0140d8fc4194706cc800a2b181a1684d15dd2fab59e07435dad3a8120
---

# [ArticulationBody](ArticulationBody.md).xDrive

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public ArticulationDrive xDrive;
```

### Description

The properties of drive along or around X.

This can be linear drive or rotational drive.  
  
The drive's `lowerLimit` and `upperLimit` must be within the range that the physics SDK defines for this joint type. If they don't, the values are automatically clamped and a warning is logged.
