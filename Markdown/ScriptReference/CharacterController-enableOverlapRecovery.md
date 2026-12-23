---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-enableOverlapRecovery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-enableOverlapRecovery.html"
source_sha256: a074344d8913f9819af40742341676382d4dcf7d0976d297b41ee08c966a19d7
---

# [CharacterController](CharacterController.md).enableOverlapRecovery

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public bool enableOverlapRecovery;
```

### Description

Enables or disables overlap recovery. Used to depenetrate character controllers from static objects when an overlap is detected.

Overlap recovery can be used to depenetrate character controllers (CCTs) from static objects when an overlap is detected. This can happen
in three main cases:  
  
 - when the CCT is directly spawned or teleported in another object  
  
 - when the CCT algorithm fails due to limited FPU accuracy  
  
 - when the "up vector" is modified, making the rotated CCT shape overlap surrounding objects  
  
 When activated, the CCT module will automatically try to resolve the penetration, and move the CCT to a safe place where it does  
  
not overlap other objects anymore. This only concerns static objects, dynamic objects are ignored by overlap recovery.  
  
When overlap recovery is not activated, it is possible for the CCTs to go through static objects. By default, overlap recovery is enabled.  
  
Overlap recovery currently works with all geometries except heightfields.
