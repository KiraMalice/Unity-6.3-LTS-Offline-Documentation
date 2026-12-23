---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.CollectElements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.CollectElements.html"
source_sha256: 7b9b98956516bee021d9bfef16554674a500baf0bfa5e38d907cdcdd30746769
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).CollectElements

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

Retrieves the set of nodes contained in this stack and its edges. The retrieved graph elements match a specific condition.
