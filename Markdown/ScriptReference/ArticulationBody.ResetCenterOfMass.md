---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.ResetCenterOfMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.ResetCenterOfMass.html"
source_sha256: 53067374d502fd7bf97c2bb206dff9e38504d4f828afb70b74db7c7824fe0cc8
---

# [ArticulationBody](ArticulationBody.md).ResetCenterOfMass

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void ResetCenterOfMass();
```

### Description

Resets the center of mass of the articulation body.

Computes the actual center of mass of the articulation body from all the attached colliders and stores it. When you call this function, the center of mass is automatically updated after any modification to the articulation body.
