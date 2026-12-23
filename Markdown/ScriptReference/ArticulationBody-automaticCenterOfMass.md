---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-automaticCenterOfMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-automaticCenterOfMass.html"
source_sha256: 3466cea290f91f0f77d3eaa139e2eb8241b98f20f7d481d9436d32c1d0c54e18
---

# [ArticulationBody](ArticulationBody.md).automaticCenterOfMass

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public bool automaticCenterOfMass;
```

### Description

Whether or not to calculate the center of mass automatically.

If enabled, the center of mass is calculated automatically based on the settings of attached [Collider](Collider.md)s. If no colliders are present, the center of mass has a default value of Vector3(0,0,0).
