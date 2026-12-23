---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CameraEvent.AfterGBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CameraEvent.AfterGBuffer.html"
source_sha256: 977b52f20342f04cc1d8eed02c1047c816f7c417acbb5cb21d4fd4f6c8f6a375
---

# [CameraEvent](Rendering.CameraEvent.md).AfterGBuffer

## Declaration

```csharp

```

### Description

After deferred rendering G-buffer is rendered.

Will be called immediately after all objects are rendered into G-buffer. The G-buffer render target(s) will be active, however they will not be set up as shader properties yet.  
  
Generally the [BeforeLighting](Rendering.CameraEvent.BeforeLighting.md) event is probably a better place to start doing custom G-buffer modifications.
