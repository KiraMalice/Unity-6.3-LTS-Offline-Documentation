---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRInputSubsystem.TryRecenter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRInputSubsystem.TryRecenter.html"
source_sha256: df1d298992c464b86558afc34688539afbdee7ed4b3547bd72fd3c3bcfb9b9f3
---

# [XRInputSubsystem](XR.XRInputSubsystem.md).TryRecenter

## Declaration

```csharp
public bool TryRecenter();
```

### Returns

**bool**
True if the method recenters the XRInputSubsystem. Returns false otherwise.

### Description

Centers the tracking features on all [InputDevice](XR.InputDevice.md)s to the current position and orientation of the head-mounted device.

This can fail depending on the TrackingOriginMode of the subsystem does not support recentering.
