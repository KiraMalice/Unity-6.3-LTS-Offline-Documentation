---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointLimits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointLimits.html"
source_sha256: 8a50a2ef48882b2c006ff58dc49fcb805b5e632a6373e77bc35fd3b908a45f86
---

# JointLimits

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

JointLimits is used by the [HingeJoint](HingeJoint.md) to limit the joints angle.

Additional resources: [HingeJoint](HingeJoint.md).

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
        limits.max = 90;
        limits.bounciness = 0;
        limits.bounceMinVelocity = 0;
        hinge.limits = limits;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [bounceMinVelocity](JointLimits-bounceMinVelocity.md) | The minimum impact velocity which will cause the joint to bounce. |
| [bounciness](JointLimits-bounciness.md) | Determines the size of the bounce when the joint hits it's limit. Also known as restitution. |
| [contactDistance](JointLimits-contactDistance.md) | Distance inside the limit value at which the limit will be considered to be active by the solver. |
| [max](JointLimits-max.md) | The upper angular limit (in degrees) of the joint. |
| [min](JointLimits-min.md) | The lower angular limit (in degrees) of the joint. |
