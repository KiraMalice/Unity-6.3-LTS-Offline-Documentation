---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Physics2D.SetLayerCollisionMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Physics2D.SetLayerCollisionMask.html"
source_sha256: d23b5ba96d88fbd2fc3215f86559a12c6a364459b6440081c531b3af239ac020
---

# [Physics2D](Physics2D.md).SetLayerCollisionMask

## Declaration

```csharp
public static void SetLayerCollisionMask(int layer,
int layerMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer | The layer to set the collision layer mask for. |
| layerMask | A mask where each bit indicates a layer and whether it can collide with `layer` or not. |

### Description

Set the collision layer mask that indicates which layer(s) the specified layer can collide with.

Additional resources: [GetLayerCollisionMask](Physics2D.GetLayerCollisionMask.md), [IgnoreLayerCollision](Physics2D.IgnoreLayerCollision.md).
