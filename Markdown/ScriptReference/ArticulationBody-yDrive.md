---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-yDrive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-yDrive.html"
source_sha256: f59125e52eb01b3f0baf766ee885851c124824051dcb79cbf25c9d6ed62f35bc
---

# [ArticulationBody](ArticulationBody.md).yDrive

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public ArticulationDrive yDrive;
```

### Description

The properties of drive along or around Y.

This can be linear drive or rotational drive.  
  
The drive's `lowerLimit` and `upperLimit` must be within the range that the physics SDK defines for this joint type. If they don't, the values are automatically clamped and a warning is logged.
