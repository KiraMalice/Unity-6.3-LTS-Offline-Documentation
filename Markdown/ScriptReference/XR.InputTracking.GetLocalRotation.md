---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.InputTracking.GetLocalRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.InputTracking.GetLocalRotation.html"
source_sha256: 7c54d37a55f00bc682fa15e402f250a5fed17e2f835ac36aa80522fbd8324f87
---

**Method group is Obsolete**

# [InputTracking](XR.InputTracking.md).GetLocalRotation

## Declaration

```csharp
Obsolete 


public static Quaternion GetLocalRotation(XR.XRNode node);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | Specifies which node's rotation should be returned. |

### Returns

**Quaternion**
The rotation of the node in its local tracking space.

### Description

**Note**: This API has been marked as obsolete in code, and is no longer in use. Please use [InputTracking.GetNodeStates](XR.InputTracking.GetNodeStates.md) and look for the [XRNodeState](XR.XRNodeState.md) with the corresponding [XRNode](XR.XRNode.md) type instead.
Gets the rotation of a specific node.

This can be used to keep objects at the same orientation as the given node. For example, if the user picks up an object you can use this method along with InputTracking.GetLocalPosition to ensure the object is correctly positioned and oriented to match the user's hand.  
  
**Note:** This function doesn't work with the following XRNode types: GameController, TrackingReference, or HardwareTracker. Use the [InputTracking.GetNodeStates](XR.InputTracking.GetNodeStates.md) method instead. See [XRNode](XR.XRNode.md) for more details.
