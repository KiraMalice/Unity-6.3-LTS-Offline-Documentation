---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Editor.ProfilerCounterDescriptor-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Editor.ProfilerCounterDescriptor-ctor.html"
source_sha256: bf52ad4562289ef06a5ab149cfa82d7ff699b6e5bdeb4e3f0f33c50bf6e6b572
---

# ProfilerCounterDescriptor Constructor

## Declaration

```csharp
public ProfilerCounterDescriptor(string name,
Unity.Profiling.ProfilerCategory category);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the Profiler counter to describe. A string. |
| category | The category of the Profiler counter to describe. A [ProfilerCategory](Unity.Profiling.ProfilerCategory.md). |

### Description

Initializes and returns an instance of [ProfilerCounterDescriptor](Unity.Profiling.Editor.ProfilerCounterDescriptor.md).

```csharp
using System;
using Unity.Profiling;
using Unity.Profiling.Editor;

[Serializable]
[ProfilerModuleMetadata("Garbage Collection")]
public class GarbageCollectionProfilerModule : ProfilerModule
{
    static readonly ProfilerCounterDescriptor[] k_ChartCounters = new ProfilerCounterDescriptor[]
    {
        new ProfilerCounterDescriptor("GC Reserved Memory", ProfilerCategory.Memory),
        new ProfilerCounterDescriptor("GC Used Memory", ProfilerCategory.Memory),
        new ProfilerCounterDescriptor("GC Allocated In Frame", ProfilerCategory.Memory),
    };

    public GarbageCollectionProfilerModule() : base(k_ChartCounters) {}
}
```

Additional resources: [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md).

---

## Declaration

```csharp
public ProfilerCounterDescriptor(string name,
string categoryName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the Profiler counter to describe, as a string. |
| categoryName | The category name of the Profiler counter to describe, as a string. |

### Description

Initializes and returns an instance of [ProfilerCounterDescriptor](Unity.Profiling.Editor.ProfilerCounterDescriptor.md).

```csharp
using System;
using Unity.Profiling;
using Unity.Profiling.Editor;

[Serializable]
[ProfilerModuleMetadata("Garbage Collection")]
public class GarbageCollectionProfilerModule : ProfilerModule
{
    static readonly ProfilerCounterDescriptor[] k_ChartCounters = new ProfilerCounterDescriptor[]
    {
        new ProfilerCounterDescriptor("GC Reserved Memory", ProfilerCategory.Memory.Name),
        new ProfilerCounterDescriptor("GC Used Memory", ProfilerCategory.Memory.Name),
        new ProfilerCounterDescriptor("GC Allocated In Frame", ProfilerCategory.Memory.Name),
    };

    public GarbageCollectionProfilerModule() : base(k_ChartCounters) {}
}
```

Additional resources: [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md).
