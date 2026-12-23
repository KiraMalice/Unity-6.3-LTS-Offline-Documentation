---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetTexture.html"
source_sha256: eff8305e0473c825bbc577c3e8541d5fd01eb8eebd56551fd4ca3db883a126ef
---

# [VisualEffect](VFX.VisualEffect.md).GetTexture

## Declaration

```csharp
public Texture GetTexture(int nameID);
```

## Declaration

```csharp
public Texture GetTexture(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Texture**
The value for the texture you specify. Returns `null` if [VisualEffect.HasTexture](VFX.VisualEffect.HasTexture.md) returns `false`.

### Description

Gets the value of a named texture property.
