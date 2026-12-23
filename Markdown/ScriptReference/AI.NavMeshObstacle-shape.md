---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-shape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-shape.html"
source_sha256: 1e50417c4d5eb2b9ffb1c30e4b34fb3d0ccd8795b8be3d478a1f0c7cf01e167a
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).shape

## Declaration

```csharp
public AI.NavMeshObstacleShape shape;
```

### Description

The shape of the obstacle.

Set or get the shape of the [NavMeshObstacle](AI.NavMeshObstacle.md).

A newly created [NavMeshObstacle](AI.NavMeshObstacle.md) has a shape of the [NavMeshObstacleShape.Box](AI.NavMeshObstacleShape.Box.md) shape.
The obstacle shapes are listed in [NavMeshObstacleShape](AI.NavMeshObstacleShape.md).

**Note:** When the shape is changed the [center](AI.NavMeshObstacle-center.md) is set back to zero.
