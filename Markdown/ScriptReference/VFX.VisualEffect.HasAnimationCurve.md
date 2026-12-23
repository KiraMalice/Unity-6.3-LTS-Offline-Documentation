---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasAnimationCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasAnimationCurve.html"
source_sha256: dc9619f95f31071a0e4c5569d1234a780f8471a7fed37d94dd588957731b61f7
---

# [VisualEffect](VFX.VisualEffect.md).HasAnimationCurve

## Declaration

```csharp
public bool HasAnimationCurve(int nameID);
```

## Declaration

```csharp
public bool HasAnimationCurve(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override an Animation Curve with the name you pass in.
