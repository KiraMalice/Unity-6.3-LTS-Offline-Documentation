---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRInputSubsystem.TrySetTrackingOriginMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRInputSubsystem.TrySetTrackingOriginMode.html"
source_sha256: a81840b3eb8d1fc2db98825d526c1fe4fae49ee6cd723955b56d19cbc229f973
---

# [XRInputSubsystem](XR.XRInputSubsystem.md).TrySetTrackingOriginMode

## Declaration

```csharp
public bool TrySetTrackingOriginMode(XR.TrackingOriginModeFlags origin);
```

### Parameters

| Parameter | Description |
| --- | --- |
| origin | The new [TrackingOriginModeFlags](XR.TrackingOriginModeFlags.md) that you'd like to change to. |

### Returns

**bool**
True if the method changes the origin. Returns false otherwise.

### Description

Attempts to set the [TrackingOriginModeFlags](XR.TrackingOriginModeFlags.md) of the subsystem.

See [XRInputSubsystem.GetSupportedTrackingOriginModes](XR.XRInputSubsystem.GetSupportedTrackingOriginModes.md) in order to see what modes this individual XRInputSubsystem supports, and [XRInputSubsystem.GetTrackingOriginMode](XR.XRInputSubsystem.GetTrackingOriginMode.md) to see the current mode.
