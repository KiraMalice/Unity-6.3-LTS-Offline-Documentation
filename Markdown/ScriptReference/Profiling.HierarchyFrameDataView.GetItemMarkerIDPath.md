---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemMarkerIDPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemMarkerIDPath.html"
source_sha256: 860da42fa502c6f83126c18548566170682576add8b393fff1ac093f8f0c9136
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemMarkerIDPath

## Declaration

```csharp
public void GetItemMarkerIDPath(int id,
List<int> outFullIdPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outFullIdPath | List filled with marker identifiers of all ancestors of the item as a result of a method call. |

### Description

Use to retrieve a list of a marker identifiers of all hierarchy item parents.

The result is written to *outFullIdPath* list which is resized if necessary.
The list contains marker identifiers of item parents in top-down order.
When [HierarchyFrameDataView.ViewModes.InvertHierarchy](Profiling.HierarchyFrameDataView.ViewModes.InvertHierarchy.md) is active, the sample stack is inverted so that each item's children represents the parent samples in the captured data.
