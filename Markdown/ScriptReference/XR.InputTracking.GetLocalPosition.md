---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputTracking.GetLocalPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputTracking.GetLocalPosition.html"
source_sha256: 54108c0759b4c6c7e92abf44ece045ec7589002ab2540ce1e3d76cd9df65fcc0
---

**Method group is Obsolete**

# [InputTracking](XR.InputTracking.md).GetLocalPosition

## Declaration

```csharp
Obsolete 


public static Vector3 GetLocalPosition(XR.XRNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | Specifies which node's position should be returned. |

### Returns

**Vector3**
The position of the node in its local tracking space.

### Description

**Note**: This API has been marked as obsolete in code, and is no longer in use. Please use [InputTracking.GetNodeStates](XR.InputTracking.GetNodeStates.md) and look for the [XRNodeState](XR.XRNodeState.md) with the corresponding [XRNode](XR.XRNode.md) type instead.
Gets the position of a specific node.

This can be used to keep objects at the same position as the given node. For example, if the user picks up an object, you can use this method along with InputTracking.GetLocalRotation to ensure the object is correctly positioned and oriented to match the user's hand.  
  
**Note:** This function doesn't work with the following XRNode types: GameController, TrackingReference, or HardwareTracker. Use the [InputTracking.GetNodeStates](XR.InputTracking.GetNodeStates.md) method instead. See [XRNode](XR.XRNode.md) for more details.
