---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GetSelectionOutlineIncludeExcludeList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GetSelectionOutlineIncludeExcludeList.html"
source_sha256: 3731a3af8a01a6202683e0927385a9c284091af3059a97a2a89c90740a73aaaa
---

**Method group is Obsolete**

# [HandleUtility](HandleUtility.md).GetSelectionOutlineIncludeExcludeList

## Declaration

```csharp
Obsolete 


public static PickingIncludeExcludeList GetSelectionOutlineIncludeExcludeList(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The allocator to use to create the PickingIncludeExcludeList object. |

### Returns

**PickingIncludeExcludeList**
The PickingIncludeExcludeList struct.

### Description

Gets the selection outline PickingIncludeExcludeList for the currently executing BatchRendererGroup.OnPerformCulling callback.

**Note**: If you call this method outside of a BatchRendererGroup.OnPerformCulling callback, it returns an empty PickingIncludeExcludeList object.
