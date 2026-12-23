---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.GetAreaCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.GetAreaCost.html"
source_sha256: b591169f9c10df1b9c682a4592cb0e517b9437911a968efb127ae6d3b5e7db1e
---

# [NavMeshAgent](AI.NavMeshAgent.md).GetAreaCost

## Declaration

```csharp
public float GetAreaCost(int areaIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| areaIndex | Area Index. |

### Returns

**float**
Current cost for specified area index.

### Description

Gets the cost for path calculation when crossing area of a particular type.

The cost of a path is the amount of "difficulty" involved in calculating it - the shortest path may not be the best if it passes over difficult ground, such as mud, snow, etc. Different types of areas are denoted by navmesh areas in Unity. The cost of a particular area is given in cost units per distance unit. Note that the cost of a path applies to the pathfinding only and does not automatically affect the movement speed of the agent when following the path. Indeed, the path's cost may denote other factors such as danger (safe but long path through a minefield) or visibility (long path that keeps a character in the shadows).
