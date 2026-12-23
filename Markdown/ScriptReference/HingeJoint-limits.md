---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HingeJoint-limits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HingeJoint-limits.html"
source_sha256: 5cd1168d294e15a86e958bb6755e5c1e420f9dba647e59305eb6f14405959b02
---

# [HingeJoint](HingeJoint.md).limits

[Switch to Manual](../Manual/class-HingeJoint.md "Go to HingeJoint Component in the Manual")

## Declaration

```csharp
public JointLimits limits;
```

### Description

Limit of angular rotation (in degrees) on the hinge joint.

The joint will be limited so that the angle is always between [JointLimits.min](JointLimits-min.md) and [JointLimits.max](JointLimits-max.md).
The joint angle is in degrees relative to the rest angle. The rest angle between the bodies is always zero at the beginning of the simulation.  
  
Additional resources: [useLimits](HingeJoint-useLimits.md), [JointLimits](JointLimits.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Set the hinge limits for a door.
        HingeJoint hinge = GetComponent<HingeJoint>();

        JointLimits limits = hinge.limits;
        limits.min = 0;
        limits.bounciness = 0;
        limits.bounceMinVelocity = 0;
        limits.max = 90;
        hinge.limits = limits;
        hinge.useLimits = true;
    }
}
```

Modifying the limits does **not** automatically enable the limits.
