---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerCategory.Internal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerCategory.Internal.html"
source_sha256: 99a9645edef8e894656e2b2207be389c7d987f654c4738ed99aae6286f19d5ba
---

# [ProfilerCategory](Unity.Profiling.ProfilerCategory.md).Internal

## Declaration

```csharp
public static Unity.Profiling.ProfilerCategory Internal;
```

### Description

Internal Unity systems Profiler category.

This Profiler category does not have its own visualization in the CPU Usage Profiler chart. Instead, Profiler samples generated with this category will add their self time to the category of their parent sample.
