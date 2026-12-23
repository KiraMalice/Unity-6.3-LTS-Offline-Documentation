---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryGraph.Optimize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryGraph.Optimize.html"
source_sha256: 99ecccaff931f39ea0ddb06125691948ef12f3593f7ca0dfc3166e5d4dd0f1a8
---

# [QueryGraph](Search.QueryGraph.md).Optimize

## Declaration

```csharp
public void Optimize(bool propagateNotToLeaves,
bool swapNotToRightHandSide);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propagateNotToLeaves | Propagate "Not" operations to leaves, so only leaves can have "Not" operations as parents. |
| swapNotToRightHandSide | Swaps "Not" operations to the right-hand side of combining operations (i.e. "And", "Or"). Useful if a "Not" operation is slow. |

### Description

Optimize the graph.

---

## Declaration

```csharp
public void Optimize(Search.QueryGraphOptimizationOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| options | Optimization options. |

### Description

Optimize the graph.
