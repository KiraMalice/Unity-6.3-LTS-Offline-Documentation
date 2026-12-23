---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.GraphView.FrameNext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.GraphView.FrameNext.html"
source_sha256: 06a4130fac64d384325d3f5a871e04adc4f66bbc682e2d1c8ed49edddabe8fe5
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphView](Experimental.GraphView.GraphView.md).FrameNext

## Declaration

```csharp
public Experimental.GraphView.EventPropagation FrameNext();
```

## Declaration

```csharp
public Experimental.GraphView.EventPropagation FrameNext(Func<GraphElement,bool> predicate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| predicate | The predicate used to sort the list of all existing graph element. |

### Returns

**EventPropagation**
Continue if no elements in graph, Stop otherwise.

### Description

Focus view on the next element after the one currently selected.
