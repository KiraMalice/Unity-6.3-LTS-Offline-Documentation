---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VisualEffect.SetGraphicsBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VisualEffect.SetGraphicsBuffer.html"
source_sha256: b53e623ffc089e82544c6c58d9421339254138ecf2ad9bde5ae2cc972b10f431
---

# [VisualEffect](VFX.VisualEffect.md).SetGraphicsBuffer

## Declaration

```csharp
public void SetGraphicsBuffer(int nameID,
GraphicsBuffer g);
```

## Declaration

```csharp
public void SetGraphicsBuffer(string name,
GraphicsBuffer g);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the property. This is the same ID that [Shader.PropertyToID](Shader.PropertyToID.md) returns. |
| name | The name of the property. |
| g | The new GraphicsBuffer value. |

### Description

Sets the value of a named GraphicsBuffer property.

Unity does not serialize this reference because GraphicsBuffer isn't a UnityEngine.Object.
