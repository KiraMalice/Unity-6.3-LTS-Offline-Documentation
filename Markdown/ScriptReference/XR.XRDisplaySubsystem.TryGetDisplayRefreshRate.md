---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.TryGetDisplayRefreshRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.TryGetDisplayRefreshRate.html"
source_sha256: efa7a68e67dd241c4a5f6bc740e73b83a570bedbdf3d9ad1b8c5fde6ff727940
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).TryGetDisplayRefreshRate

## Declaration

```csharp
public bool TryGetDisplayRefreshRate(out float displayRefreshRate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hmdRefreshRate | Outputs the display refresh rate in Hz. |

### Returns

**bool**
Returns true if the display refresh rate is available. Returns false if that rate is unavailable.

### Description

Retrieves the refresh rate of the display as reported by the XR Plugin.

The XR plugin uses the display refresh rate as the target frame rate. This can be useful information for synchronizing fixed updates.  
  
 Statistics are only available for SDKs that support this method, and they can vary based on hardware, the SDK, and the frame. You should always check the return value of this method before you use the statistic value from the out parameter.
