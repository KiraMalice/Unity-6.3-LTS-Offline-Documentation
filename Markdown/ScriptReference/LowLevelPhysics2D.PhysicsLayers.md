---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsLayers.html"
source_sha256: a4649cb73b3b11246712623ebac546aaa24bee623e04aec4a87296ada296b3c6
---

# PhysicsLayers

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

This provides a common method to retrieving layer information.
If a [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md) asset is assigned then the full layers ([PhysicsLowLevelSettings2D.physicsLayerNames](LowLevelPhysics2D.PhysicsLowLevelSettings2D-physicsLayerNames.md)) will be used if [PhysicsLowLevelSettings2D.useFullLayers](LowLevelPhysics2D.PhysicsLowLevelSettings2D-useFullLayers.md) is also active.
If no [PhysicsLowLevelSettings2D](LowLevelPhysics2D.PhysicsLowLevelSettings2D.md) asset is assigned then the global layers (See UnityEngine.LayerMask) will be used.

### Static Properties

| Property | Description |
| --- | --- |
| [InvalidLayerOrdinal](LowLevelPhysics2D.PhysicsLayers.InvalidLayerOrdinal.md) | Indicates an invalid layer ordinal. This is typically used when retrieving a layer ordinal but a name could not be found. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetLayerMask](LowLevelPhysics2D.PhysicsLayers.GetLayerMask.md) | Get a PhysicsMask for the specified layer name(s). |
| [GetLayerName](LowLevelPhysics2D.PhysicsLayers.GetLayerName.md) | Get a layer name for the specified layer ordinal (index). |
| [GetLayerOrdinal](LowLevelPhysics2D.PhysicsLayers.GetLayerOrdinal.md) | Get a layer ordinal (index) for the specified layer name. This is not a 32-bit mask but simply the layer ordinal (index) associated with the specified layer name. |
