---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.CameraCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.CameraCallback.html"
source_sha256: eaa77582410fe03e8335fdfdede74d3026cb14c803b1fb0655566cc21e4e4434
---

# [Camera](Camera.md).CameraCallback

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public delegate void CameraCallback(Camera cam);
```

### Description

Delegate type for camera callbacks.

Use this with [Camera.onPreCull](Camera-onPreCull.md), [Camera.onPreRender](Camera-onPreRender.md) or [Camera.onPostRender](Camera-onPostRender.md) to get callbacks when any camera does rendering.  
  
Camera that invokes the callback will be passed as the argument.  
  
Additional resources: [onPreCull](Camera-onPreCull.md), [onPreRender](Camera-onPreRender.md), [onPostRender](Camera-onPostRender.md).
