---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.FramePrev.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.FramePrev.html"
source_sha256: 7be8db939e04aa6747ccbeb2ad1cb93111f707c6fc2e16027ab625d260777364
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).FramePrev

## Declaration

```csharp
public Experimental.GraphView.EventPropagation FramePrev();
```

## Declaration

```csharp
public Experimental.GraphView.EventPropagation FramePrev(Func<GraphElement,bool> predicate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| predicate | The predicate used to sort the list of all existing graph element. |

### Returns

**EventPropagation**
Continue if no elements in graph, Stop otherwise.

### Description

Focus view on the previous element before the one currently selected.
