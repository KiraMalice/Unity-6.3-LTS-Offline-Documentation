---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetTextureDimension.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetTextureDimension.html"
source_sha256: 41ea75ce4d83437fbe17481a39c20f0d7858b1f0ca8617cc2a6ad9deca6fca56
---

# [VisualEffect](VFX.VisualEffect.md).GetTextureDimension

## Declaration

```csharp
public Rendering.TextureDimension GetTextureDimension(int nameID);
```

## Declaration

```csharp
public Rendering.TextureDimension GetTextureDimension(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Gets expected texture dimension for a named exposed texture.
