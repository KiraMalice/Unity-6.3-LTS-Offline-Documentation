---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemChildren.html"
source_sha256: b0a7e978f72de1ba849c28a9fffbd38e4bd82dfdfee85ce7c0bba9afb72c8ebe
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemChildren

## Declaration

```csharp
public void GetItemChildren(int id,
List<int> outChildren);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outChildren | List filled with item child identifiers as a result of a method call. |

### Description

Retrieves a list of hierarchy item children.

The result is written to *outChildren* list which is resized if necessary.
The list contains identifiers of item children in order defined by sorting parameters.
Identifier defines a specific tree view item in the current frame hierarchy. Different frames have different identifiers for the tree items.  
  
*GetItemChildren* call builds next hierarchy level making child data available for retrieval.  
  
Additional resources: TreeViewItem.children.
