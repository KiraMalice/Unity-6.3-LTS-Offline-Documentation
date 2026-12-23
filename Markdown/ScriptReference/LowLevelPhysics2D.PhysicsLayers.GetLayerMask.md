---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsLayers.GetLayerMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsLayers.GetLayerMask.html"
source_sha256: 570f8bddf8248dc98d0083021f470a9abf1695978189e803e0b9191596826e22
---

# [PhysicsLayers](LowLevelPhysics2D.PhysicsLayers.md).GetLayerMask

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsMask GetLayerMask(params string[] layerNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerNames | The layer names (case sensitive) to find a combined physics mask for. |

### Returns

**PhysicsMask**
The combined physics mask for the layer names that were found. Unity produces a console warning for each layer name that isn't found and leaves it out of the mask, so if no names are found, [PhysicsMask.None](LowLevelPhysics2D.PhysicsMask.None.md) is returned.

### Description

Get a [PhysicsMask](LowLevelPhysics2D.PhysicsMask.md) for the specified layer name(s).

Use this method to build the category and contact masks for a [ContactFilter](LowLevelPhysics2D.PhysicsShape.ContactFilter.md) so a shape only collides with the layers it needs to.
Create the layers in a [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md) asset first.
When the full layers are active and more than one layer has the same name, the mask includes every layer with that name.
