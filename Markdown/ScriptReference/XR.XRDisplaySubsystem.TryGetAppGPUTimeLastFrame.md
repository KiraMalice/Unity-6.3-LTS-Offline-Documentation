---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.TryGetAppGPUTimeLastFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.TryGetAppGPUTimeLastFrame.html"
source_sha256: ff4b5ab2c248afa101b81fbd49d13f025c4dae81f4d1b7ecc1f14a8302f49f35
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).TryGetAppGPUTimeLastFrame

## Declaration

```csharp
public bool TryGetAppGPUTimeLastFrame(out float gpuTimeLastFrame);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gpuTimeLastFrame | Outputs the time spent by the GPU during the last frame. |

### Returns

**bool**
Returns true if the GPU time spent on the last frame is available. Returns false if that time is unavailable.

### Description

Retrieves the time the GPU has spent on executing commands from the application's last frame, as reported by the XR Plugin. Measured in seconds.

You can use this method to get more accurate timing information from the SDK, including information about GPU time spent in SDK-specific layers.  
  
 Statistics are only available for SDKs that support this method, and they can vary based on hardware, the SDK, and the frame. You should always check the return value of this method before you use the statistic value from the out parameter.
