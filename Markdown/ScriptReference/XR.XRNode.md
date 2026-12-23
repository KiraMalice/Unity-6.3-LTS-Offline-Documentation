---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNode.html"
source_sha256: 3afd4fbbc412ca88551cd4c152e20403a75fa4bb9a7440a34b050132b82ae749
---

# XRNode

enumeration

## Declaration

```csharp

```

### Description

Enumeration of XR nodes which can be updated by XR input or sent haptic data.

**Note:** The types GameController, TrackingReference, and HardwareTracker are considered non-singleton nodes, as there can be many of each available. As a result, InputTracking.GetLocalPosition, and InputTracking.GetLocalRotation will not work with those values. Please use [InputTracking.GetNodeStates](XR.InputTracking.GetNodeStates.md) instead.
**Note:** Only XR nodes with valid haptic devices as endpoints can be sent haptic data.

### Properties

| Property | Description |
| --- | --- |
| [LeftEye](XR.XRNode.LeftEye.md) | Node representing the left eye. |
| [RightEye](XR.XRNode.RightEye.md) | Node representing the right eye. |
| [CenterEye](XR.XRNode.CenterEye.md) | Node representing a point between the left and right eyes. |
| [Head](XR.XRNode.Head.md) | Node representing the user's head. |
| [LeftHand](XR.XRNode.LeftHand.md) | Node representing the left hand. |
| [RightHand](XR.XRNode.RightHand.md) | Node representing the right hand. |
| [GameController](XR.XRNode.GameController.md) | Represents a tracked game Controller not associated with a specific hand. |
| [TrackingReference](XR.XRNode.TrackingReference.md) | Represents a stationary physical device that can be used as a point of reference in the tracked area. |
| [HardwareTracker](XR.XRNode.HardwareTracker.md) | Represents a physical device that provides tracking data for objects to which it is attached. |
