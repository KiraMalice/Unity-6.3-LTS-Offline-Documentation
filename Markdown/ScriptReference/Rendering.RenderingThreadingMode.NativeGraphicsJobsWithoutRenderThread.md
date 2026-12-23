---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderingThreadingMode.NativeGraphicsJobsWithoutRenderThread.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderingThreadingMode.NativeGraphicsJobsWithoutRenderThread.html"
source_sha256: 4c6d36a7f2d3ff98cadb488a129f19c5371d1208eea9ff7c7bbd5d8be468af60
---

# [RenderingThreadingMode](Rendering.RenderingThreadingMode.md).NativeGraphicsJobsWithoutRenderThread

## Declaration

```csharp

```

### Description

Generates intermediate graphics commands via several worker threads and converts them into low-level platform API graphics commands.

In this mode, the main thread processes the application's high-level code and issues an intermediate representation of the required graphics commands for some of it.  
The main thread can also dispatch Graphics Jobs commands that describe bigger chunks of the high-level code, to several other worker threads.  
  
  
The worker threads also convert the Graphics Jobs into the platform's low-level graphics API commands.   
On some platforms you can test this mode by passing the command line argument `-gfx-enable-gfx-jobs -gfx-disable-mt-rendering` to an application built with BuildSettings option [BuildOptions.Development](BuildOptions.Development.md).
