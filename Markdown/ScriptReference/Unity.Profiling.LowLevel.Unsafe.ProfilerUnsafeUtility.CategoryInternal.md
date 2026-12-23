---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryInternal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CategoryInternal.html"
source_sha256: f622ff792e89e925067e90cfedf1b34bbaa95c226d3f881ea48bcbceb8e12eec
---

# [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).CategoryInternal

## Declaration

```csharp
public static ushort CategoryInternal;
```

### Description

Internal Unity systems Profiler category.

This Profiler category does not have its own visualization in the CPU Usage Profiler chart. Instead, Profiler samples generated with this category will add their self time to the category of their parent sample.
