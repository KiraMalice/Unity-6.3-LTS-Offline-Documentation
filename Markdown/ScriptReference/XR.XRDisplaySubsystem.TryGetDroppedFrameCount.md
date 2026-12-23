---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.TryGetDroppedFrameCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.TryGetDroppedFrameCount.html"
source_sha256: a3e41dd764c7361e3fab77e7260b71a3b00e0f9f5640a23a9f81e4bdb1852f21
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).TryGetDroppedFrameCount

## Declaration

```csharp
public bool TryGetDroppedFrameCount(out int droppedFrameCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| droppedFrameCount | Outputs the number of frames dropped since the last update. |

### Returns

**bool**
Returns true if the dropped frame count is available. Returns false otherwise.

### Description

Retrieves the number of dropped frames reported by the XR Plugin.

Use this method for games and applications that you want to scale content or settings dynamically in order to maximise frame rates. XR applications and games must run at a consistent, high frame rate. If an application has too many draw calls or calculations, it may have to "drop" frames in order to keep a high frame rate. When the SDK reports that the application is dropping frames, the application can adjust settings, disable objects, or perform other actions to reduce overhead.  
  
 Statistics are only available for SDKs that support this method, and they can vary based on hardware, the SDK, and the frame. You should always check the return value of this method before you use the statistic value from the out parameter.
