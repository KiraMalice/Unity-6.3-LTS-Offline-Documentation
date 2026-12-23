---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GetPickingIncludeExcludeList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GetPickingIncludeExcludeList.html"
source_sha256: f75fbc31c56ba646462543d3ba0988e1ef0a9ce3aeb7727eb184f7f82c4eedf9
---

**Method group is Obsolete**

# [HandleUtility](HandleUtility.md).GetPickingIncludeExcludeList

## Declaration

```csharp
Obsolete 


public static PickingIncludeExcludeList GetPickingIncludeExcludeList(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use to create the PickingIncludeExcludeList object. |

### Returns

**PickingIncludeExcludeList**
The PickingIncludeExcludeList struct.

### Description

Gets the picking PickingIncludeExcludeList for the currently executing BatchRendererGroup.OnPerformCulling callback.

**Note**: If you call this method outside of a BatchRendererGroup.OnPerformCulling callback, it returns an empty PickingIncludeExcludeList object.
