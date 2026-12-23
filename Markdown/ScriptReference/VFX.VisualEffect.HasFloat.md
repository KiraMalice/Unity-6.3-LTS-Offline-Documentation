---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasFloat.html"
source_sha256: 8c1dec706762cde1764fa3d215ccd96c8ac79b04643c4fe362c095dc26a65ed9
---

# [VisualEffect](VFX.VisualEffect.md).HasFloat

## Declaration

```csharp
public bool HasFloat(int nameID);
```

## Declaration

```csharp
public bool HasFloat(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a float with the name you pass in.
