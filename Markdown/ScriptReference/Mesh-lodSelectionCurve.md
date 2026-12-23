---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-lodSelectionCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-lodSelectionCurve.html"
source_sha256: 792d481fd4ad582f9c256e2a22b8b5fb76598fd3d8a4328934b58b016002a48d
---

# [Mesh](Mesh.md).lodSelectionCurve

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Mesh.LodSelectionCurve lodSelectionCurve;
```

### Description

This struct represents the parameters that Unity uses to calculate which Mesh LOD level to select. It contains the lodBias and lodSlope properties, which scale logarithmically using screen space pixel area.
