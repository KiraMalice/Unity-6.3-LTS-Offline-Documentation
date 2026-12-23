---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.CollectElements.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.CollectElements.html"
source_sha256: a16a7f78d003a07e785c90e782b1971309110618bfc4baf343db81f815024318
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).CollectElements

## Declaration

```csharp
public static void CollectElements(IEnumerable<GraphElement> elements,
HashSet<GraphElement> collectedElementSet,
Func<GraphElement,bool> conditionFunc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| elements | The enumerable of graph elements to select from. |
| collectedElementSet | The set of matching graph elements. |
| conditionFunc | A function that determines whether a graph element is added to the set of matching graph elements. |

### Description

Retrieves the set of elements that match a specified condition. The matching elements are selected from an enumerable of graph elements.
