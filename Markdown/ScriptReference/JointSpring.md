---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointSpring.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointSpring.html"
source_sha256: 88fe80e96b431c6326e17e6f698858e95b9c1d0256539ed233957615a641d396
---

# JointSpring

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

JointSpring is used add a spring force to [HingeJoint](HingeJoint.md) and [PhysicsMaterial](PhysicsMaterial.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        HingeJoint hinge = GetComponent<HingeJoint>();

        // Make the spring reach shoot for a 70 degree angle.
        // This could be used to fire off a catapult.

        JointSpring spring = hinge.spring;
        spring.spring = 10;
        spring.damper = 3;
        spring.targetPosition = 70;
        hinge.spring = spring;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [damper](JointSpring-damper.md) | The damper force uses to dampen the spring. |
| [spring](JointSpring-spring.md) | The spring forces used to reach the target position. |
| [targetPosition](JointSpring-targetPosition.md) | The target position the joint attempts to reach. |
