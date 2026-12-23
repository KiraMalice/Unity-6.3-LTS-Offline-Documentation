---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasGradient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasGradient.html"
source_sha256: 691066bf96aa09a73bd360c1ce5899c9225b3152d3f403bd97608b358ea1eef1
---

# [VisualEffect](VFX.VisualEffect.md).HasGradient

## Declaration

```csharp
public bool HasGradient(int nameID);
```

## Declaration

```csharp
public bool HasGradient(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a Gradient with the name you pass in.
