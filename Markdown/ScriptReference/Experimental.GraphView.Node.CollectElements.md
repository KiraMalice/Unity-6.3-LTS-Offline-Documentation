---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Node.CollectElements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Node.CollectElements.html"
source_sha256: 2f1651e95aa3ab5309fc3b87d11569e130fec2f785c2928795f50c4335231085
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Node](Experimental.GraphView.Node.md).CollectElements

## Declaration

```csharp
public void CollectElements(HashSet<GraphElement> collectedElementSet,
Func<GraphElement,bool> conditionFunc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collectedElementSet | The set of matching edges. |
| conditionFunc | A function that determines whether an edge is added to the set of matching edges. |

### Description

Retrieves the set of edges that match a specified condition. The tested edges are connected to this node.
