---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Editor.ProfilerCounterDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Editor.ProfilerCounterDescriptor.html"
source_sha256: 99884ed09371cbebeabbc37384c6ab68916e958fd732ac97cfa313bde813afe4
---

# ProfilerCounterDescriptor

struct in
Unity.Profiling.Editor

## Declaration

```csharp

```

### Description

Provides a descriptor for a Profiler counter.

Used to describe a [Profiler Counter](https://docs.unity3d.com/Packages/com.unity.profiling.core@latest/index.html?subfolder=/api/Unity.Profiling.ProfilerCounter-1.html) or
[Profiler Counter Value](https://docs.unity3d.com/Packages/com.unity.profiling.core@latest/index.html?subfolder=/api/Unity.Profiling.ProfilerCounterValue-1.html),
often within a [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md) or [ProfilerModuleViewController](Unity.Profiling.Editor.ProfilerModuleViewController.md).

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

Additional resources: [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md), [ProfilerModuleViewController](Unity.Profiling.Editor.ProfilerModuleViewController.md).

### Properties

| Property | Description |
| --- | --- |
| [CategoryName](Unity.Profiling.Editor.ProfilerCounterDescriptor.CategoryName.md) | The category name of the described Profiler counter. |
| [Name](Unity.Profiling.Editor.ProfilerCounterDescriptor.Name.md) | The name of the described Profiler counter. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ProfilerCounterDescriptor](Unity.Profiling.Editor.ProfilerCounterDescriptor-ctor.md) | Initializes and returns an instance of ProfilerCounterDescriptor. |
