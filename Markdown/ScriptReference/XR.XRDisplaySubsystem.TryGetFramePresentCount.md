---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.TryGetFramePresentCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.TryGetFramePresentCount.html"
source_sha256: a47a29bf96f4509fbdc9e5a64fcb42bd4018fe786c8bc14fbb212b723c642144
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).TryGetFramePresentCount

## Declaration

```csharp
public bool TryGetFramePresentCount(out int framePresentCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| framePresentCount | Outputs the number of times the current frame has been presented. |

### Returns

**bool**
Returns true if the current frame count is available. Returns false otherwise.

### Description

Retrieves the number of times the current frame has been drawn to the device as reported by the XR Plugin.

If performance degrades, some SDKs draw the current frame multiple times. You can use the frame present count to see if the SDK has presented the same frame to the viewer multiple times.  
  
 Statistics are only available for SDKs that support this method, and they can vary based on hardware, the SDK, and the frame. You should always check the return value of this method before you use the statistic value from the out parameter.
