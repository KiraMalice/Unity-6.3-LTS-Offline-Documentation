---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRStats.TryGetGPUTimeLastFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRStats.TryGetGPUTimeLastFrame.html"
source_sha256: ba8b67a900407db34ae226dd0f62831fc1fbdb8933067c73980aa06b9535f93d
---

**Method group is Obsolete**

# [XRStats](XR.XRStats.md).TryGetGPUTimeLastFrame

## Declaration

```csharp
Obsolete 


public static bool TryGetGPUTimeLastFrame(out float gpuTimeLastFrame);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gpuTimeLastFrame | Outputs the time spent by the GPU last frame. |

### Returns

**bool**
True if the GPU time spent last frame is available, false otherwise.

### Description

Retrieves the time spent by the GPU last frame, in seconds, as reported by the XR SDK.

On SDKs that support it, this method allows access to more accurate timing information from the SDK itself. This information can take into account GPU time spent in SDK-specific layers.  
  
Statistics are not always available and can vary based on hardware, SDK, and even frame to frame. As such it is important to check the return value of this method before using the statistic value from the out parameter.
