---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderingThreadingMode.LegacyJobified.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderingThreadingMode.LegacyJobified.html"
source_sha256: 5c969fa01dd0277a1e1ff3cb5fbc0c3343fd109f49eb9862376dc1956d8650bc
---

# [RenderingThreadingMode](Rendering.RenderingThreadingMode.md).LegacyJobified

## Declaration

```csharp

```

### Description

Generates intermediate graphics commands via several worker threads. A single render thread then converts them into low-level platform API graphics commands.

In this mode, several job worker threads process the application's high-level code and issue an intermediate representation of all the required graphics commands.  
A separate single render thread reads those intermediate graphics commands, and forwards them to an internal class **GfxDevice[Platform]** that converts them into the platform's low-level graphics API commands.   
  
On some platforms this mode can be tested by passing command line argument `-force-gfx-jobs legacy` to an application built with BuildSettings option [BuildOptions.Development](BuildOptions.Development.md) .
