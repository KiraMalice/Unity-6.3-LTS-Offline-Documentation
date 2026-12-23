---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.GetCategoryByName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.GetCategoryByName.html"
source_sha256: d88fc31b907b91d2e7cb58690acc2348591e3121ae85d3fd14e6427f25891ee5
---

# [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).GetCategoryByName

## Declaration

```csharp
public static ushort GetCategoryByName(char* name,
int nameLen);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Category name. |
| nameLen | Category name length. |

### Returns

**ushort**
Returns Profiler category identifier.

### Description

Gets the Profiler category identifier.
