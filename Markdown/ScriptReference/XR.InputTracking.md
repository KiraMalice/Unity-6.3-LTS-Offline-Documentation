---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputTracking.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputTracking.html"
source_sha256: 392b32d083faedb79b4a77f0fadfb5004370c3f9bedcceb927a0c7d624e3bc1b
---

# InputTracking

class in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

A collection of methods and properties for accessing XR input devices by their XR Node representation.

XR devices can be accessed in different ways, with the XR Node representing a physical input source such as a head position, hand, or camera.  
See [XR Input](../Manual/xr_input.md) for an overview of accessing XR devices.

### Static Methods

| Method | Description |
| --- | --- |
| [GetNodeStates](XR.InputTracking.GetNodeStates.md) | Describes all currently connected XRNodes and provides available tracking states for each. |

### Events

| Event | Description |
| --- | --- |
| [nodeAdded](XR.InputTracking-nodeAdded.md) | Called when a tracked node is added to the underlying XR system. |
| [nodeRemoved](XR.InputTracking-nodeRemoved.md) | Called when a tracked node is removed from the underlying XR system. |
| [trackingAcquired](XR.InputTracking-trackingAcquired.md) | Called when a tracked node begins reporting tracking information. |
| [trackingLost](XR.InputTracking-trackingLost.md) | Called when a tracked node stops reporting tracking information. |
