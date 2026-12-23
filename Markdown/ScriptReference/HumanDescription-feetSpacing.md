---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanDescription-feetSpacing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanDescription-feetSpacing.html"
source_sha256: 060bd4cd5a667f8c5f3fcd70d56d57d68875ac1ac9abaa04b005f0be507795b6
---

# [HumanDescription](HumanDescription.md).feetSpacing

## Declaration

```csharp
public float feetSpacing;
```

### Description

Modification to the minimum distance between the feet of a humanoid model.

When a humanoid model has unusually large feet (a cartoon-like character, say) the meshes for the feet can sometimes interpenetrate during IK movement. The default value for `feetSpacing` is zero, but using a larger value will increase the minimum distance that is maintained between the feet and avoid interpenetration.
