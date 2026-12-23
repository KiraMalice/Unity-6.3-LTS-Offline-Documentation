---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetGradient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetGradient.html"
source_sha256: e8c423a18f916e2066f4585b64de9919ba4e6bcd23ac010b65d658a5814af9c7
---

# [VisualEffect](VFX.VisualEffect.md).GetGradient

## Declaration

```csharp
public Gradient GetGradient(int nameID);
```

## Declaration

```csharp
public Gradient GetGradient(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Gradient**
The value for the Gradient you specify. Returns an empty Gradient if [VisualEffect.HasGradient](VFX.VisualEffect.HasGradient.md) returns `false`.

### Description

Gets the value of a named Gradient property.
