---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Editor.ProfilerModuleMetadataAttribute-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Editor.ProfilerModuleMetadataAttribute-ctor.html"
source_sha256: 2e0a192ec7b3166a6953d6c5d2d4bc607a4ec0bc035d386418ee8a64fa41523a
---

# ProfilerModuleMetadataAttribute Constructor

## Declaration

```csharp
public ProfilerModuleMetadataAttribute(string displayName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| displayName | The display name of the attributed module. |

### Description

Initializes and returns an instance of [ProfilerModuleMetadataAttribute](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.md).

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
