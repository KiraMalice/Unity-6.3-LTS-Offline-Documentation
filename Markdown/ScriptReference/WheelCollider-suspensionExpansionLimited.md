---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider-suspensionExpansionLimited.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider-suspensionExpansionLimited.html"
source_sha256: e67688d34c7e82e718e9cf7b37cf72f42128589920889a5a7d3d58e14e198cac
---

# [WheelCollider](WheelCollider.md).suspensionExpansionLimited(bool)

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| active | Turns on/off the property |

### Description

Limits the expansion velocity of the Wheel Collider's suspension. If you set this property on a Rigidbody that has several Wheel Colliders, such as a vehicle, then it affects all other Wheel Colliders on the Rigidbody.

If you use a Wheel Collider that has extreme values for Suspension Spring properties, such as [suspensionSpring.damper](JointSpring-spring.md) or [suspensionSpring.spring](JointSpring-spring.md), the large damping forces might make the vehicle stick to the ground, instead of lifting off. While it's best practice to use realistic damping ratios, you can use this property to limit the velocity of suspension.  
  
In more detail, the simulation checks whether the suspension can extend to the target length in the given simulation time step. If it can, Unity computes the suspension force as usual, otherwise it sets the force to zero. If you use this feature, it results in a slightly more realistic behavior at the potential cost of losing control when steering the vehicle.
