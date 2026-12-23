---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetCategoriesCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetCategoriesCount.html"
source_sha256: 68a5e52be79a2612362ef10a0d21cf6d49161a69c89549f58c71d5d0395dbe58
---

# [Profiler](Profiling.Profiler.md).GetCategoriesCount

## Declaration

```csharp
public static uint GetCategoriesCount();
```

### Returns

**uint**
Returns number of [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) registered in Profiler.

### Description

Returns number of [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) registered in Profiler.

Returns a total number of [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) registered in the Profiler. Can be used together with [Profiler.GetAllCategories](Profiling.Profiler.GetAllCategories.md) to pre-allocate a container to the required size.
