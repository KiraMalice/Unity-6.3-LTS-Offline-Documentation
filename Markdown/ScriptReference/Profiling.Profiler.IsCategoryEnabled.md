---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.IsCategoryEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.IsCategoryEnabled.html"
source_sha256: 447cf7412f0612ea5a71174632d414d8b48e977e5e545c62e9d4dea8efbb44ad
---

# [Profiler](Profiling.Profiler.md).IsCategoryEnabled

## Declaration

```csharp
public static bool IsCategoryEnabled(Unity.Profiling.ProfilerCategory category);
```

### Parameters

| Parameter | Description |
| --- | --- |
| category | Which category you want to check the state of. |

### Returns

**bool**
Returns whether or not a given [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) is currently enabled.

### Description

Returns whether or not a given [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) is currently enabled.

Enabled categories emit stats and samples. Each enabled category adds to the profiler overhead.
To disable a category, either close the corresponding chart in the [ProfilerWindow](ProfilerWindow.md) or call [Profiler.SetCategoryEnabled](Profiling.Profiler.SetCategoryEnabled.md).
