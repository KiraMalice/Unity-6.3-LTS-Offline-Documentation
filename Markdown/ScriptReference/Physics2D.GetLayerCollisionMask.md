---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.GetLayerCollisionMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.GetLayerCollisionMask.html"
source_sha256: 3f8cb87aee0e1b9b0af24a1463a0df5cd37daed2a0fc458ad5999671701f0ecf
---

# [Physics2D](Physics2D.md).GetLayerCollisionMask

## Declaration

```csharp
public static int GetLayerCollisionMask(int layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer | The layer to retrieve the collision layer mask for. |

### Returns

**int**
A mask where each bit indicates a layer and whether it can collide with `layer` or not.

### Description

Get the collision layer mask that indicates which layer(s) the specified layer can collide with.

Additional resources: [SetLayerCollisionMask](Physics2D.SetLayerCollisionMask.md), [IgnoreLayerCollision](Physics2D.IgnoreLayerCollision.md).
