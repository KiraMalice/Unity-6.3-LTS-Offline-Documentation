---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.HasTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.HasTexture.html"
source_sha256: 2f8e1e51694c422c76be294503fc701b8eddb392b94ce45b0548fd26d9a7b957
---

# [VisualEffect](VFX.VisualEffect.md).HasTexture

## Declaration

```csharp
public bool HasTexture(int nameID);
```

## Declaration

```csharp
public bool HasTexture(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Description

Checks if the Visual Effect can override a texture with the name you pass in.
