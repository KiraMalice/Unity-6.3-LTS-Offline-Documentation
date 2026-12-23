---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.ExternalGPUProfiler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.ExternalGPUProfiler.html"
source_sha256: 2772654d80f7c39d340c30aefc18168960bc95d6c745104452b40d0bb4130c94
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# ExternalGPUProfiler

class in
UnityEngine.Experimental.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The ExternalGPUProfiler API allows developers to programatically take GPU frame captures in conjunction with supported external GPU profilers.  
GPU frame captures can be used to both analyze performance and debug graphics related issues.

GPU captures can be taken when running using the API both in Editor and in standalone development builds.  
The ExternalGPUProfiler API supports both PIX and RenderDoc.  
  
  
**PIX Specific Support**  
Support for PIX is only available on Windows desktop when using the DirectX 12 rendering API.  
**NOTE:** The entire editor will be captured when capturing a frame in editor.  
  
**RenderDoc Specific Support**  
Support for RenderDoc is available when running on both Windows and Linux desktop.  
Supported rendering APIs include DirectX 12, DirectX 11, and Vulkan.  
**NOTE:** Only the game view will be captured when capturing a frame in editor.

### Static Methods

| Method | Description |
| --- | --- |
| [BeginGPUCapture](Experimental.Rendering.ExternalGPUProfiler.BeginGPUCapture.md) | Begins the current GPU frame capture in the external GPU profiler. |
| [EndGPUCapture](Experimental.Rendering.ExternalGPUProfiler.EndGPUCapture.md) | Ends the current GPU frame capture in the external GPU profiler. |
| [IsAttached](Experimental.Rendering.ExternalGPUProfiler.IsAttached.md) | Returns true when a development build is launched by an external GPU profiler. |
