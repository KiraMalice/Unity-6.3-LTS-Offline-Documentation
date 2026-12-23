---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.SetCategoryEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.SetCategoryEnabled.html"
source_sha256: 30d6d178f848893673db5b321285116b024ecb26a96d5c30ee9beedd38539f36
---

# [Profiler](Profiling.Profiler.md).SetCategoryEnabled

## Declaration

```csharp
public static void SetCategoryEnabled(Unity.Profiling.ProfilerCategory category,
bool enabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| category | The category you want to enable or disable. |
| enabled | Enable or disable the collection of data for this category. |

### Description

Enable or disable a given [ProfilerCategory](Unity.Profiling.ProfilerCategory.md).

Disable a category to stop it from emitting stats and samples. Disabling categories that you are not interested in is a way to reduce the Profiler overhead. If you turn a category back on after you profile a frame with a disabled [ProfilerCategory](Unity.Profiling.ProfilerCategory.md), this only turns on collection for subsequent frames.  
  
**Note**: If the [ProfilerWindow](ProfilerWindow.md) is open when starting to profile, it will override the enabled/disabled categories to reflect which charts are open at the time.  
  
To query the current state of a category, use [Profiler.IsCategoryEnabled](Profiling.Profiler.IsCategoryEnabled.md).
