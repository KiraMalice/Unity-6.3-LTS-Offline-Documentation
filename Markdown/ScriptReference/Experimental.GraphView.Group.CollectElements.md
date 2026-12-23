---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Group.CollectElements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Group.CollectElements.html"
source_sha256: f0325155c20adead0940cc6105dc8632d83eb2f50018e6098e00458d141a8cd3
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Group](Experimental.GraphView.Group.md).CollectElements

## Declaration

```csharp
public void CollectElements(HashSet<GraphElement> collectedElementSet,
Func<GraphElement,bool> conditionFunc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| collectedElementSet | The set of matching graph elements. |
| conditionFunc | A function that determines whether a graph element is added to the set of matching graph elements. |

### Description

Retrieves a set of graph elements that match a specified condition. The matching graph elements are selected from this group.
