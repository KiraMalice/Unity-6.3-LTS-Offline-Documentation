---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.ICollectibleElement.CollectElements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.ICollectibleElement.CollectElements.html"
source_sha256: 327dbd0239f50ae79ff62ce0dd4b146b26e19b7eec0abab7341c0e76bda72a0b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ICollectibleElement](Experimental.GraphView.ICollectibleElement.md).CollectElements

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

Retrieves a set of graph elements that match a specified condition. The graph elements are collected from the elements associated with implementor of this interface.
