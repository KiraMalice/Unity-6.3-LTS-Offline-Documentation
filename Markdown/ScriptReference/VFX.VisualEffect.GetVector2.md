---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.GetVector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.GetVector2.html"
source_sha256: 058f7c1d472c5385c8d79349cb2c5fbcd0e78b434373d586e293331a007914ca
---

# [VisualEffect](VFX.VisualEffect.md).GetVector2

## Declaration

```csharp
public Vector2 GetVector2(int nameID);
```

## Declaration

```csharp
public Vector2 GetVector2(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |

### Returns

**Vector2**
The value for the Vector2 you specify. Returns `Vector2.zero` if [VisualEffect.HasVector2](VFX.VisualEffect.HasVector2.md) returns `false`.

### Description

Gets the value of a named Vector2 property.
