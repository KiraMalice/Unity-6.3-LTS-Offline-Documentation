---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRNodeState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRNodeState.html"
source_sha256: f0b89beaf48d9b76a18fe3021cf0318dc62368b6d3a89d2610fd0513f5b4ef24
---

# XRNodeState

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Describes the state of a node tracked by an XR system.

To track available XR nodes and acquire state data, handle the [InputTracking.nodeAdded](XR.InputTracking-nodeAdded.md) and [InputTracking.nodeRemoved](XR.InputTracking-nodeRemoved.md) events or call [InputTracking.GetNodeStates](XR.InputTracking.GetNodeStates.md).  
Not all XR platforms provide complete tracking data. Use the methods [XRNodeState.TryGetPosition](XR.XRNodeState.TryGetPosition.md), [XRNodeState.TryGetRotation](XR.XRNodeState.TryGetRotation.md), etc. to read the data if it's available.  
  
 XR devices can be accessed in different ways, with the XR Node representing a physical input source such as a head position, hand, or camera.  
See [XR Input](../Manual/xr_input.md) for an overview of accessing XR devices.

### Properties

| Property | Description |
| --- | --- |
| [acceleration](XR.XRNodeState-acceleration.md) | Sets the vector representing the current acceleration of the tracked node. |
| [angularAcceleration](XR.XRNodeState-angularAcceleration.md) | Sets the vector representing the current angular acceleration of the tracked node. |
| [angularVelocity](XR.XRNodeState-angularVelocity.md) | Sets the vector representing the current angular velocity of the tracked node. |
| [nodeType](XR.XRNodeState-nodeType.md) | The type of the tracked node as specified in XRNode. |
| [position](XR.XRNodeState-position.md) | Sets the vector representing the current position of the tracked node. |
| [rotation](XR.XRNodeState-rotation.md) | Sets the quaternion representing the current rotation of the tracked node. |
| [tracked](XR.XRNodeState-tracked.md) | Set to true if the node is presently being tracked by the underlying XR system, and false if the node is not presently being tracked by the underlying XR system. |
| [uniqueID](XR.XRNodeState-uniqueID.md) | The unique identifier of the tracked node. |
| [velocity](XR.XRNodeState-velocity.md) | Sets the vector representing the current velocity of the tracked node. |

### Public Methods

| Method | Description |
| --- | --- |
| [TryGetAcceleration](XR.XRNodeState.TryGetAcceleration.md) | Attempt to retrieve a vector representing the current acceleration of the tracked node. |
| [TryGetAngularAcceleration](XR.XRNodeState.TryGetAngularAcceleration.md) | Attempt to retrieve a Vector3 representing the current angular acceleration of the tracked node. |
| [TryGetAngularVelocity](XR.XRNodeState.TryGetAngularVelocity.md) | Attempt to retrieve a Vector3 representing the current angular velocity of the tracked node. |
| [TryGetPosition](XR.XRNodeState.TryGetPosition.md) | Attempt to retrieve a vector representing the current position of the tracked node. |
| [TryGetRotation](XR.XRNodeState.TryGetRotation.md) | Attempt to retrieve a quaternion representing the current rotation of the tracked node. |
| [TryGetVelocity](XR.XRNodeState.TryGetVelocity.md) | Attempt to retrieve a vector representing the current velocity of the tracked node. |
