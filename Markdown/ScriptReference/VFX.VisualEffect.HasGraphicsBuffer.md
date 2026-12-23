---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasGraphicsBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasGraphicsBuffer.html"
source_sha256: d3717b44b13d02b33ef817359c76442195c1e6b8027c587a42a2167ed5c2fcf1
---

# [VisualEffect](VFX.VisualEffect.md).HasGraphicsBuffer

## Declaration

```csharp
public bool HasGraphicsBuffer(int nameID);
```

## Declaration

```csharp
public bool HasGraphicsBuffer(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a GraphicsBuffer with the name you pass in.
