---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.TryGetMotionToPhoton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.TryGetMotionToPhoton.html"
source_sha256: 0786af26ceaacea4cd05f84987ebcbea889c96f2157d4795d612e0d0f5816aec
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).TryGetMotionToPhoton

## Declaration

```csharp
public bool TryGetMotionToPhoton(out float motionToPhoton);
```

### Parameters

| Parameter | Description |
| --- | --- |
| motionToPhoton | Outputs the motion-to-photon value. |

### Returns

**bool**
Returns true if the motion-to-photon value is available. Returns false otherwise.

### Description

Retrieves the motion-to-photon value as reported by the XR Plugin.

The motion-to-photon represents latency. This latency is the difference between the last predicted tracking information and the moment that the scan-line of the target frame lights up on the display. You can use this to determine application latency.  
  
 Statistics are only available for SDKs that support this method, and they can vary based on hardware, the SDK, and the frame. You should always check the return value of this method before you use the statistic value from the out parameter.
