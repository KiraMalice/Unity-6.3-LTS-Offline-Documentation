---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRStats.TryGetFramePresentCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRStats.TryGetFramePresentCount.html"
source_sha256: 4bb7a05ea89cb19ef3e769c41a90dc876627224cb51c3e751774f69e6f80bfd1
---

**Method group is Obsolete**

# [XRStats](XR.XRStats.md).TryGetFramePresentCount

## Declaration

```csharp
Obsolete 


public static bool TryGetFramePresentCount(out int framePresentCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| framePresentCount | Outputs the number of times the current frame has been presented. |

### Returns

**bool**
True if the frame present count is available, false otherwise.

### Description

Retrieves the number of times the current frame has been drawn to the device as reported by the XR SDK.

If performance degrades, some SDKs may choose to draw the current frame multiple times with or without some kind of adaptation to compensate. The frame present count can tell if the SDK has presented the same frame to the viewer multiple times.  
  
Statistics are not always available and can vary based on hardware, SDK, and even frame to frame. As such it is important to check the return value of this method before using the statistic value from the out parameter.
