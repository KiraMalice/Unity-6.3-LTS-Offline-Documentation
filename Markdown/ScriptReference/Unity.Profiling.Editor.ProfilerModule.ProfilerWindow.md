---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Editor.ProfilerModule.ProfilerWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Editor.ProfilerModule.ProfilerWindow.html"
source_sha256: f3164f9137bdfdc6d12f7b4148ba63e6eef5a122230c45de2412faa7960e62d5
---

# [ProfilerModule](Unity.Profiling.Editor.ProfilerModule.md).ProfilerWindow

## Declaration

```csharp
protected ProfilerWindow ProfilerWindow;
```

### Description

The Profiler window that the module instance belongs to.

Use this property to construct a [ProfilerModuleViewController](Unity.Profiling.Editor.ProfilerModuleViewController.md) while overriding [ProfilerModule.CreateDetailsViewController](Unity.Profiling.Editor.ProfilerModule.CreateDetailsViewController.md). You can also use this property to subscribe to Profiler window events, such as [ProfilerWindow.SelectedFrameIndexChanged](ProfilerWindow.SelectedFrameIndexChanged.md).  
  
A [ProfilerWindow](ProfilerWindow.md). Read-only.  
  
Additional resources: [ProfilerWindow.SelectedFrameIndexChanged](ProfilerWindow.SelectedFrameIndexChanged.md), [ProfilerModule.CreateDetailsViewController](Unity.Profiling.Editor.ProfilerModule.CreateDetailsViewController.md), [ProfilerModuleViewController](Unity.Profiling.Editor.ProfilerModuleViewController.md).
