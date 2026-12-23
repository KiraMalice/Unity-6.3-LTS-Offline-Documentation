---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-carving.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-carving.html"
source_sha256: 5c3b04f283aa0d180e5e93f558347b2bda4afc5914dc511f3b97a07ca48f0e70
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).carving

## Declaration

```csharp
public bool carving;
```

### Description

Should this obstacle make a cut-out in the navmesh.

When enabled, this changes the navmesh by cutting out a hole. The shape of the hole is based on the size and shape set on [NavMeshObstacle](AI.NavMeshObstacle.md) and the navmesh bake settings for radius and height.  
  
When the obstacle moves, the carved hole will also move but to reduce CPU overhead the hole is only recalculated when necessary. The recalculation logic has two options: 1) carve when stationary, 2) carve when moved.  
  
"Carve when stationary" is the default behavior and is used when [carveOnlyStationary](AI.NavMeshObstacle-carveOnlyStationary.md) is set to true. The obstacle is treated as moving when it has moved more than the distance set by [carvingMoveThreshold](AI.NavMeshObstacle-carvingMoveThreshold.md). At this time, the carved hole is removed. When the obstacle has stopped moving, and has been stationary more than [carvingTimeToStationary](AI.NavMeshObstacle-carvingTimeToStationary.md) seconds, the obstacles is treated stationary and carving is updated again. While the obstacle is moving, the agents will avoid it using the collision avoidance, but will not plan paths around it. This mode is generally the best choice in terms of performance. It is good match when the game object is controlled by physics (i.e. crates and barrels).  
  
"Carve when moved" behavior is used when [carveOnlyStationary](AI.NavMeshObstacle-carveOnlyStationary.md) is set to false. In this mode the carved hole is updated when the obstacle has moved more than the distance set by [carvingMoveThreshold](AI.NavMeshObstacle-carvingMoveThreshold.md). This mode is well suited for large slowly moving obstacles, for example a tank that is being avoided by infantry.
