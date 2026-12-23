---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ParsedQuery_2.Optimize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ParsedQuery_2.Optimize.html"
source_sha256: a47fc3976f31f00a34fc3def0d0ef63aee6461023ea1ac938e9f4d3b748c58fb
---

# [ParsedQuery<T0,T1>](Search.ParsedQuery_2.md).Optimize

## Declaration

```csharp
public void Optimize(bool propagateNotToLeaves,
bool swapNotToRightHandSide);
```

## Declaration

```csharp
public void Optimize(Search.QueryGraphOptimizationOptions options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| propagateNotToLeaves | Propagate "Not" operations to leaves, so only leaves can have "Not" operations as parents. |
| swapNotToRightHandSide | Swaps "Not" operations to the right-hand side of combining operations (i.e. "And", "Or"). Useful if a "Not" operation is slow. |
| options | Optimization options. |

### Description

Optimizes the query by optimizing the underlying filtering graph.
