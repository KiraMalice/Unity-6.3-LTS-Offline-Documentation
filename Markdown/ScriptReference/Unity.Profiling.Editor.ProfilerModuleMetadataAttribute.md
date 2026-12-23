---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.html"
source_sha256: f4488047300e5b62bf6003bad6c6b19cce98f94c343bacbf376d8b5e7b42415b
---

# ProfilerModuleMetadataAttribute

class in
Unity.Profiling.Editor

## Declaration

```csharp

```

### Description

Provides metadata related to a [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md), such as its name and icon path.

You must attribute a [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md) derived type with [ProfilerModuleMetadataAttribute](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.md) for Unity to display it in the Profiler window.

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

### Properties

| Property | Description |
| --- | --- |
| [DisplayName](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.DisplayName.md) | The attributed Profiler module’s display name. |
| [IconPath](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.IconPath.md) | The path to the attributed Profiler module’s icon. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ProfilerModuleMetadataAttribute](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute-ctor.md) | Initializes and returns an instance of ProfilerModuleMetadataAttribute. |
