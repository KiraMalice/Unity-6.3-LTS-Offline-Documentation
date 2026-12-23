---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.QueryGraphOptimizationOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.QueryGraphOptimizationOptions.html"
source_sha256: 5e10871fd6dc082d204dc32db51320b7028c6a0f3b595cbc682e0756a6a26edc
---

# QueryGraphOptimizationOptions

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Structure containing the different options used to optimize a query graph.

### Properties

| Property | Description |
| --- | --- |
| [propagateNotToLeaves](Search.QueryGraphOptimizationOptions-propagateNotToLeaves.md) | Propagate "Not" operations to leaves, so only leaves can have "Not" operations as parents. |
| [swapFilterFunctionsToRightHandSide](Search.QueryGraphOptimizationOptions-swapFilterFunctionsToRightHandSide.md) | Swaps filter functions to the right-hand side of combining operations (i.e. "And", "Or"). Useful if those filter operations are slow. |
| [swapNotToRightHandSide](Search.QueryGraphOptimizationOptions-swapNotToRightHandSide.md) | Swaps "Not" operations to the right-hand side of combining operations (i.e. "And", "Or"). Useful if a "Not" operation is slow. |
