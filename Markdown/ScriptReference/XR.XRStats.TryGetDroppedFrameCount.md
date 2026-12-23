---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRStats.TryGetDroppedFrameCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRStats.TryGetDroppedFrameCount.html"
source_sha256: 2cd7abd351b373069e3f081adbd5961429c98471ce098d92baf4de03a67c87c1
---

**Method group is Obsolete**

# [XRStats](XR.XRStats.md).TryGetDroppedFrameCount

## Declaration

```csharp
Obsolete 


public static bool TryGetDroppedFrameCount(out int droppedFrameCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| droppedFrameCount | Outputs the number of frames dropped since the last update. |

### Returns

**bool**
True if the dropped frame count is available, false otherwise.

### Description

Retrieves the number of dropped frames reported by the XR SDK.

The number of dropped frames can be useful to games or applications that wish to dynamically scale content or settings in order to maximize frame rate. It is important for XR applications to run at a consistent, high frame rate. If an application is drawing too much or making too many calculations, it may be unable to maintain a high frame rate and "drop" frames. When the SDK reports that frames are being dropped, the game or application can adjust settings, disable objects, or perform other actions to reduce overhead.  
  
Statistics are not always available and can vary based on hardware, SDK, and even frame to frame. As such it is important to check the return value of this method before using the statistic value from the out parameter.
