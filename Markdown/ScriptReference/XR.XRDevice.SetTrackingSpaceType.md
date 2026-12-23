---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDevice.SetTrackingSpaceType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDevice.SetTrackingSpaceType.html"
source_sha256: e9feb616df38f0ac1bcb1f6227e0920bc936981d25441497b8efb503bb6a2394
---

**Method group is Obsolete**

# [XRDevice](XR.XRDevice.md).SetTrackingSpaceType

## Declaration

```csharp
Obsolete 


public static bool SetTrackingSpaceType(TrackingSpaceType trackingSpaceType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| TrackingSpaceType | The TrackingSpaceType the device should switch to. |

### Returns

**bool**
True on success. False if the given TrackingSpaceType is not supported or the device fails to switch.

### Description

Sets the device's current TrackingSpaceType. Returns true on success. Returns false if the given TrackingSpaceType is not supported or the device fails to switch.
