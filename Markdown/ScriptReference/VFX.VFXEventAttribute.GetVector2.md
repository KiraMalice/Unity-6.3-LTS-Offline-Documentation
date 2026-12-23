---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXEventAttribute.GetVector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXEventAttribute.GetVector2.html"
source_sha256: b090b96b1a5d0e0c7421837ec96fb84419923937e37ede26c0dffcdd2a6424a0
---

# [VFXEventAttribute](VFX.VFXEventAttribute.md).GetVector2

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
The value for the Vector2 you specify. Returns `Vector2.zero` if [VFXEventAttribute.HasVector2](VFX.VFXEventAttribute.HasVector2.md) returns `false`.

### Description

Use this method to get the value of a named Vector2 property from the VFXEventAttribute.
