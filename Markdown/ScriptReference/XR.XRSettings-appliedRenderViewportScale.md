---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-appliedRenderViewportScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-appliedRenderViewportScale.html"
source_sha256: c3a3a8c8dfe43a201e6feae32fa642786100b531c393ff2d410154fc44b1755d
---

# [XRSettings](XR.XRSettings.md).appliedRenderViewportScale

## Declaration

```csharp
public static float appliedRenderViewportScale;
```

### Description

Fetches how much of the allocated display texture is applied by the active stereo device at the current frame.

The scale factor is fetched by the device and can change from frame to frame.
If this value is observed during the gameplay logic it refers to the applied viewport scale of previous frame, if observed during rendering logic it is related to the current frame.
[XRSettings.renderViewportScale](XR.XRSettings-renderViewportScale.md) can influence the scale factor but the XR device can decide to ignore or change it.
