---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.GetLayerCost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.GetLayerCost.html"
source_sha256: 16a8129b7fe60b57d091194ad1f05fd8b7b0455bedd605b24660557594dfdb17
---

**Method group is Obsolete**

# [NavMeshAgent](AI.NavMeshAgent.md).GetLayerCost

## Declaration

```csharp
Obsolete 


public float GetLayerCost(int layer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layer | Layer index. |

### Returns

**float**
Current cost of specified layer.

### Description

Gets the cost for crossing ground of a particular type.

The cost of a path is the amount of "difficulty" involved in following it - the shortest path may not be the quickest if it passes over difficult ground, such as mud, snow, etc. Different types of ground are denoted by navmesh layers in Unity. The cost of a particular layer is given in cost units per distance unit. Note that the cost of a path applies to the pathfinding only and does not automatically affect the movement speed of the agent when following the path. Indeed, the path's cost may denote other factors such as danger (safe but long path through a minefield) or visibility (long path that keeps a character in the shadows).
