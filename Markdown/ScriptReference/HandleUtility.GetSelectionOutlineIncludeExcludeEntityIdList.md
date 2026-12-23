---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GetSelectionOutlineIncludeExcludeEntityIdList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GetSelectionOutlineIncludeExcludeEntityIdList.html"
source_sha256: 68034acbbd5eb163e009233a29b4c842d68e6b8815ffeaa63b3d012206a6d8e7
---

# [HandleUtility](HandleUtility.md).GetSelectionOutlineIncludeExcludeEntityIdList

## Declaration

```csharp
public static PickingIncludeExcludeEntityIdList GetSelectionOutlineIncludeExcludeEntityIdList(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use to create the [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) object. |

### Returns

**PickingIncludeExcludeEntityIdList**
The [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) struct.

### Description

Gets the selection outline [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) for the currently executing BatchRendererGroup.OnPerformCulling callback.

**Note**: If you call this method outside of a BatchRendererGroup.OnPerformCulling callback, it returns an empty [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) object.
