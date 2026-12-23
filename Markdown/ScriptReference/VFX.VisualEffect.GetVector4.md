---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetVector4.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetVector4.html"
source_sha256: 0eee78406faee0246c3001fc6b1769fe65ad465b93fc4228a1de3d59fe52e73e
---

# [VisualEffect](VFX.VisualEffect.md).GetVector4

## Declaration

```csharp
public Vector4 GetVector4(int nameID);
```

## Declaration

```csharp
public Vector4 GetVector4(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Vector4**
The value for the Vector4 you specify. Returns `Vector4.zero` if [VisualEffect.HasVector4](VFX.VisualEffect.HasVector4.md) returns `false`.

### Description

Gets the value of a named Vector4 or Color property.
