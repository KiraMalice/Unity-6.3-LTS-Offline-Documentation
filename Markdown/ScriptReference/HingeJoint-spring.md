---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HingeJoint-spring.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HingeJoint-spring.html"
source_sha256: 589b2e7f3b61d495c02bf78128c6bd794b0951358cf55002ea086bd2d3b97407
---

# [HingeJoint](HingeJoint.md).spring

[Switch to Manual](../Manual/class-HingeJoint.md "Go to HingeJoint Component in the Manual")

## Declaration

```csharp
public JointSpring spring;
```

### Description

The spring attempts to reach a target angle by adding spring and damping forces.

The [JointSpring.spring](JointSpring-spring.md) force attempts to reach the target angle. A larger value makes the spring reach the target position faster.  
  
The [JointSpring.damper](JointSpring-damper.md) force dampens the angular velocity. A larger value makes the spring reach the goal slower.  
  
The spring reaches for the [JointSpring.targetPosition](JointSpring-targetPosition.md) angle in degrees relative to the rest angle. The rest angle between the bodies is always zero at the beginning of the simulation.  
  
Additional resources: [useSpring](HingeJoint-useSpring.md), [JointSpring](JointSpring.md), [useAcceleration](HingeJoint-useAcceleration.md).

```csharp
using UnityEngine;
using System.Collections;


public class HingeExample : MonoBehaviour
{
    void Start()
    {
        HingeJoint hinge = GetComponent<HingeJoint>();

        // Make the spring reach shoot for a 70 degree angle.
        // This could be used to fire off a catapult.

        JointSpring hingeSpring = hinge.spring;
        hingeSpring.spring = 10;
        hingeSpring.damper = 3;
        hingeSpring.targetPosition = 70;
        hinge.spring = hingeSpring;
        hinge.useSpring = true;
    }
}
```

Modifying the spring does **not** automatically enable it.  
  
Enabling the [motor](HingeJoint-motor.md) **overrides** the spring, given the spring was enabled. If the motor is again disabled the spring will be restored.
