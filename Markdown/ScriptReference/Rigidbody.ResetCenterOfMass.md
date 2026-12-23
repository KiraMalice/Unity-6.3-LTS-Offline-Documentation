---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.ResetCenterOfMass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.ResetCenterOfMass.html"
source_sha256: 9aaa7ac2321905bff8c86cb7459138fb5f0772a742adffb81c3575b7047fc429
---

# [Rigidbody](Rigidbody.md).ResetCenterOfMass

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void ResetCenterOfMass();
```

### Description

Reset the center of mass of the rigidbody.

Computes the actual center of mass of the rigidbody from all the colliders attached, and stores it. After calling this function, the center of mass will get updated automatically after any modification to the rigidbody.
