---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-appliedViewportScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-appliedViewportScale.html"
source_sha256: e196aeb93ef34d030cff3e7428c06f15af86f51ac07210b613b4595887c87559
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).appliedViewportScale

## Declaration

```csharp
public float appliedViewportScale;
```

### Description

The portion of the allocated display texture used by the active stereo device for the current frame.

The scale factor is fetched from the device and can change from frame to frame.
If you access this value during gameplay logic ([LateUpdate](MonoBehaviour.LateUpdate.md) or earlier), the value is the applied viewport scale of previous frame. If you access this value during rendering logic ([OnPreCull](MonoBehavior.OnPreCull.md) or later), the value is for the current frame.  
  
 The [XRDisplaySubsystem.scaleOfAllViewports](XR.XRDisplaySubsystem-scaleOfAllViewports.md) setting can influence the scale factor, but the XR device can decide to ignore or change it.  
  
 This property can range between 0 and 1. For example, a value of 0.5 indicates that one quarter of the allocated texture will be used for the display (half the width and half the height). The origin of the area used depends on the graphics API. For example, Vulkan and DirectX use the top-left portion of the texture, whereas OpenGL uses the bottom-left.
