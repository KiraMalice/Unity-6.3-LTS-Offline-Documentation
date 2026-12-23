---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerCategoryDescription.Name.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerCategoryDescription.Name.html"
source_sha256: 4fc2414dd622254fa1dad826c7397d703cf180afef2708ad87f47f5bdbdbd621
---

# [ProfilerCategoryDescription](Unity.Profiling.LowLevel.Unsafe.ProfilerCategoryDescription.md).Name

## Declaration

```csharp
public string Name;
```

### Description

Gets Profiler category name as string.

**Note:**
Accessing this property allocates a new managed string on every access, which contributes to GC allocated memory. As such, this might slow down the performance of your application.
