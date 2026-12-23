---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemDescendantsThatHaveChildren.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemDescendantsThatHaveChildren.html"
source_sha256: f9254e6dd2380e3366fa644db89bd4485dedf987373e96f34ace5d848455b371
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemDescendantsThatHaveChildren

## Declaration

```csharp
public void GetItemDescendantsThatHaveChildren(int id,
List<int> outChildren);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outChildren | List filled with item all child identifiers which have children. |

### Description

Use to retrieve a list of a hierarchy item descendants which have other children.

The result is written to *outChildren* list which is resized if necessary.
The call builds the whole hierarchy view tree and can be expensive.  
  
Additional resources: TreeView.GetDescendantsThatHaveChildren.
