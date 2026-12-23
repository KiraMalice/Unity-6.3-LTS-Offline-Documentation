---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.TryGetCompositorGPUTimeLastFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.TryGetCompositorGPUTimeLastFrame.html"
source_sha256: 256f0a497d9ec0a669d4cd002aacebe291a988b0a55e0302e642eaef1894e986
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).TryGetCompositorGPUTimeLastFrame

## Declaration

```csharp
public bool TryGetCompositorGPUTimeLastFrame(out float gpuTimeLastFrameCompositor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gpuTimeLastFrameCompositor | Outputs the time spent by the GPU for the compositor during the last frame. |

### Returns

**bool**
Returns true if the GPU time spent on the last frame is available. Returns false if that time is unavailable.

### Description

Retrieves the amount of time that the GPU spent executing the compositor renderer during the last frame, as reported by the XR Plugin. Measured in seconds.

You can use this method to get more accurate timing information from the SDK, including information about GPU time spent in SDK-specific layers.  
  
 Statistics are only available for SDKs that support this method, and they can vary based on hardware, the SDK, and the frame. You should always check the return value of this method before you use the statistic value from the out parameter.
