---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.LodSelectionCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.LodSelectionCurve.html"
source_sha256: 728f0062dacca7967c4b3113033abb4c5684144ba69938af549a787a8e64c54f
---

# LodSelectionCurve

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp

```

### Description

This struct represents the parameters that Unity uses to calculate which Mesh LOD level to select. It contains the lodBias and lodSlope properties, which scale logarithmically using screen space pixel area.

### Properties

| Property | Description |
| --- | --- |
| [lodBias](Mesh.LodSelectionCurve-lodBias.md) | Bias for level of detail selection calculation. |
| [lodSlope](Mesh.LodSelectionCurve-lodSlope.md) | The slope parameter that Unity uses when calculating which Mesh LOD level to select. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsValid](Mesh.LodSelectionCurve.IsValid.md) | Returns true if the lodSlope value is greater than 0.0001f. |
