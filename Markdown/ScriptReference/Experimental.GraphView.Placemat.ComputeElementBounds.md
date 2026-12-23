---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.Placemat.ComputeElementBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.Placemat.ComputeElementBounds.html"
source_sha256: 0e673c63bf2c99b33a167f7803fa22fb30f5f26680a15c4413109eeb99209b80
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [Placemat](Experimental.GraphView.Placemat.md).ComputeElementBounds

## Declaration

```csharp
public static bool ComputeElementBounds(ref Rect pos,
List<GraphElement> elements,
Experimental.GraphView.Placemat.MinSizePolicy ensureMinSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pos | The position, if computed. |
| elements | The list of elements. |
| ensureMinSize | Whether to consider the minimum size of the placemat while computing the bounds. |

### Returns

**bool**
Returns true if bounds were computed, or false otherwise.

### Description

Calculates the bounds of a list of graph elements.
