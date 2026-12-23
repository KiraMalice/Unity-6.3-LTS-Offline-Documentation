---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Editor.ProfilerModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Editor.ProfilerModule.html"
source_sha256: 87fd457bfceae7e6a3dfd8bb88491de2e0ec5d6aa64617585e1a33ac638dd365
---

# ProfilerModule

class in
Unity.Profiling.Editor

## Declaration

```csharp

```

### Description

Represents a Profiler module in the Profiler window.

Use ProfilerModule to extend the Profiler window with custom Profiler modules.
You can use ProfilerModule with the [Profiling Core package](https://docs.unity3d.com/Packages/com.unity.profiling.core@latest),
to expose and visualize performance metrics for your own systems in the Profiler window.  
  
To define a [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md) derived type, use an [Editor script](../Manual/SpecialFolders.md) inside your project or package and attribute it with the [ProfilerModuleMetadataAttribute](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.md).
At a minimum, you must define the Profiler module’s name and chart counters, as shown below. The Profiler window automatically displays any [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md) derived types present in your project.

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

    public GarbageCollectionProfilerModule() : base(k_ChartCounters) { }
}
```

When a Profiler module is selected in the Profiler window, Unity displays the module's **Details View**,
which contains additional, relevant performance data. By default, a module’s **Details View** displays a list of its chart’s counters
alongside their current values in the selected frame. You can implement a custom **Details View** to present a bespoke visualization
of your performance data when the module is selected. For more information, see [ProfilerModule.CreateDetailsViewController](Unity.Profiling.Editor.ProfilerModule.CreateDetailsViewController.md).  
  
Additional resources: [ProfilerModuleMetadataAttribute](Unity.Profiling.Editor.ProfilerModuleMetadataAttribute.md), [ProfilerCounterDescriptor](Unity.Profiling.Editor.ProfilerCounterDescriptor.md), [ProfilerModuleChartType](Unity.Profiling.Editor.ProfilerModuleChartType.md), [ProfilerModuleViewController](Unity.Profiling.Editor.ProfilerModuleViewController.md).

### Properties

| Property | Description |
| --- | --- |
| [DisplayName](Unity.Profiling.Editor.ProfilerModule.DisplayName.md) | The module’s display name. |
| [ProfilerWindow](Unity.Profiling.Editor.ProfilerModule.ProfilerWindow.md) | The Profiler window that the module instance belongs to. |

### Public Methods

| Method | Description |
| --- | --- |
| [CreateDetailsViewController](Unity.Profiling.Editor.ProfilerModule.CreateDetailsViewController.md) | Creates a View Controller object that draws the Profiler module’s Details View in the Profiler window. Unity calls this method automatically when the module is selected in the Profiler window. |
