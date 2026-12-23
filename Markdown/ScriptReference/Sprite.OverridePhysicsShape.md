---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprite.OverridePhysicsShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprite.OverridePhysicsShape.html"
source_sha256: eefabfcd7d8eb0b70e390fc08fca4bcce8c989f0436a5b6418cbd3ef15099f10
---

# [Sprite](Sprite.md).OverridePhysicsShape

[Switch to Manual](../Manual/class-Sprite.md "Go to Sprite Component in the Manual")

## Declaration

```csharp
public void OverridePhysicsShape(IList<Vector2[]> physicsShapes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| physicsShapes | A multidimensional list of points in [Sprite.rect](Sprite-rect.md) space denoting the physics shape outlines. |

### Description

Sets up a new Sprite physics shape.

The positions are in [Sprite.rect](Sprite-rect.md) space and this space is from [Rect.zero](Rect-zero.md) to [Rect.size](Rect-size.md). Pivot offset and transformation to unit space are done automatically. Values outside of the Rect bounds are valid and are transformed based on [Sprite.rect](Sprite-rect.md) space.  
  
Each internal array of physics shape outlines must have more than 2 positions to be able to describe a shape.  
  
Additional resources: [Sprite.rect](Sprite-rect.md).
