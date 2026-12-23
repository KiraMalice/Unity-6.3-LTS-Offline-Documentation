---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-zDrive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-zDrive.html"
source_sha256: ea499b5cebd18ed831be6e6ebf9b210df654982ddec5863454738e7123a25cd6
---

# [ArticulationBody](ArticulationBody.md).zDrive

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public ArticulationDrive zDrive;
```

### Description

The properties of drive along or around Z.

This can be linear drive or rotational drive.  
  
The drive's `lowerLimit` and `upperLimit` must be within the range that the physics SDK defines for this joint type. If they don't, the values are automatically clamped and a warning is logged.
