---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-carvingTimeToStationary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-carvingTimeToStationary.html"
source_sha256: 5b235a4495aa3315d5b709491f22f7d532646675267f45de7c84491b57e8d3f8
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).carvingTimeToStationary

## Declaration

```csharp
public float carvingTimeToStationary;
```

### Description

Time to wait until obstacle is treated as stationary (when carving and carveOnlyStationary are enabled).

If the [NavMeshObstacle](AI.NavMeshObstacle.md) has been moving, and becomes still, We wait `carvingTimeToStationary` time until the obstacle is treated stationary by the carving system. See [carving](AI.NavMeshObstacle-carving.md) for full description of different carving behaviors.
