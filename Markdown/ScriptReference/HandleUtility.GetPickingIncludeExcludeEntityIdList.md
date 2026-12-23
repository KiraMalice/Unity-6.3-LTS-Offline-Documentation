---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GetPickingIncludeExcludeEntityIdList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GetPickingIncludeExcludeEntityIdList.html"
source_sha256: e22093917fc3dbe5fb29a1e7acf8133ed4f5bcf46f5ac942683bdb7df0df7152
---

# [HandleUtility](HandleUtility.md).GetPickingIncludeExcludeEntityIdList

## Declaration

```csharp
public static PickingIncludeExcludeEntityIdList GetPickingIncludeExcludeEntityIdList(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use to create the [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) object. |

### Returns

**PickingIncludeExcludeEntityIdList**
The [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) struct.

### Description

Gets the picking [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) for the currently executing BatchRendererGroup.OnPerformCulling callback.

**Note**: If you call this method outside of a BatchRendererGroup.OnPerformCulling callback, it returns an empty [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md) object.
