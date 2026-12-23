---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.HierarchyFrameDataView.GetItemAncestors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.HierarchyFrameDataView.GetItemAncestors.html"
source_sha256: 4921b6814c0b4030844877772a8c4e363a967af2963a337d4819750ea51adbd8
---

# [HierarchyFrameDataView](Profiling.HierarchyFrameDataView.md).GetItemAncestors

## Declaration

```csharp
public void GetItemAncestors(int id,
List<int> outAncestors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Hierarchy item identifier. |
| outAncestors | List filled with item ancestor identifiers as a result of a method call. |

### Description

Retrieves a list of hierarchy item ancestors.

The result is written to *outAncestors* list which is resized if necessary.
The list contains identifiers of item parents in bottom-up order.  
  
Additional resources: TreeView.GetAncestors.
