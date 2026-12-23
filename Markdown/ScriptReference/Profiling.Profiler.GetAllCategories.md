---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Profiler.GetAllCategories.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Profiler.GetAllCategories.html"
source_sha256: f1830b6aa7d2c242572f44e1852230b9b0bcaf72bb30ba4b6bf77e08f0be8b1b
---

# [Profiler](Profiling.Profiler.md).GetAllCategories

## Declaration

```csharp
public static void GetAllCategories(ProfilerCategory[] categories);
```

## Declaration

```csharp
public static void GetAllCategories(NativeArray<ProfilerCategory> categories);
```

### Description

Returns all [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) registered in Profiler.

Fills the provided array with a list of [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) registered in the Profiler. It is a user's responsibility to provide an array with enough space. Returns first N [ProfilerCategory](Unity.Profiling.ProfilerCategory.md) where N is the size of the provided array if the size isn't enough. Use together with [Profiler.GetCategoriesCount](Profiling.Profiler.GetCategoriesCount.md) to get the required size.
