---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CreateFlow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.CreateFlow.html"
source_sha256: b8af25e2aaca91f670c56c2db48b9260f58df2e9f03e8f3316dd23799876321f
---

# [ProfilerUnsafeUtility](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.md).CreateFlow

## Declaration

```csharp
public static uint CreateFlow(ushort categoryId);
```

### Returns

**uint**
Returns flow identifier.

### Description

Create a new Profiler flow identifier.

Use Profiler flow to highlight dependencies in multithreaded code.  
  
Additional resources: [FlowEvent](Unity.Profiling.LowLevel.Unsafe.ProfilerUnsafeUtility.FlowEvent.md), [CPU Usage Profiler module](../Manual/ProfilerCPU.md).
