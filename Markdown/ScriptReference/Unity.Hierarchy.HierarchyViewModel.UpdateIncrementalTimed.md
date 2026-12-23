---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.UpdateIncrementalTimed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.UpdateIncrementalTimed.html"
source_sha256: 57a02e2dd510b5563f6599fb472ff99d0cbf9112d7ed27505b7fea759541728d
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).UpdateIncrementalTimed

## Declaration

```csharp
public bool UpdateIncrementalTimed(double milliseconds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| milliseconds | The time period in milliseconds. |

### Returns

**bool**
`true` if additional invocations are needed to complete the update, `false` otherwise.

### Description

Updates the hierarchy view model incrementally until a time limit is reached.
