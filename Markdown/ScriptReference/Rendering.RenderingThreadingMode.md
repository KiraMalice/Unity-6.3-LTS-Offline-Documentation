---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderingThreadingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderingThreadingMode.html"
source_sha256: e81849318fe56b81ea0a8b78a02eabb5c78931af260d1c925ef3bc216af15ab2
---

# RenderingThreadingMode

enumeration

## Declaration

```csharp

```

### Description

Options for the application's actual rendering threading mode.

The combination of Player Settings [PlayerSettings.MTRendering](PlayerSettings.MTRendering.md), [PlayerSettings.graphicsJobs](PlayerSettings-graphicsJobs.md) and [PlayerSettings.graphicsJobMode](PlayerSettings-graphicsJobMode.md), as well as the target platform capabilities decides the rendering threading mode during the start of the Unity Editor or Standalone. After startup, you can use the property [SystemInfo.renderingThreadingMode](SystemInfo-renderingThreadingMode.md) to query the rendering threading mode.  
To specify whether graphics jobs threading mode is allowed in the Editor, use the **Allow Graphics Jobs in Editor** checkbox in the Jobs panel of the [Preferences Window](../Manual/preferences-jobs.md). Enabling this option lets Unity use the graphics jobs threading mode in the Editor when graphics jobs is enabled in Player Settings.

### Properties

| Property | Description |
| --- | --- |
| [Direct](Rendering.RenderingThreadingMode.Direct.md) | Use the Direct enum to directly render your application from the main thread. |
| [SingleThreaded](Rendering.RenderingThreadingMode.SingleThreaded.md) | Use SingleThreaded for internal debugging. It uses only a single thread to simulate RenderingThreadingMode.MultiThreaded. |
| [MultiThreaded](Rendering.RenderingThreadingMode.MultiThreaded.md) | Generates intermediate graphics commands via the main thread. The render thread converts them into low-level platform API graphics commands. |
| [LegacyJobified](Rendering.RenderingThreadingMode.LegacyJobified.md) | Generates intermediate graphics commands via several worker threads. A single render thread then converts them into low-level platform API graphics commands. |
| [NativeGraphicsJobs](Rendering.RenderingThreadingMode.NativeGraphicsJobs.md) | Main thread generates intermediate graphics commands. Render thread converts them into low-level platform API graphics commands. Render thread can also dispatch graphics jobs to several worker threads. |
| [NativeGraphicsJobsWithoutRenderThread](Rendering.RenderingThreadingMode.NativeGraphicsJobsWithoutRenderThread.md) | Generates intermediate graphics commands via several worker threads and converts them into low-level platform API graphics commands. |
| [NativeGraphicsJobsSplitThreading](Rendering.RenderingThreadingMode.NativeGraphicsJobsSplitThreading.md) | Generates intermediate graphics commands via several worker threads and render thread dispatches several worker threads to convert them into low-level platform API graphics commands. |
