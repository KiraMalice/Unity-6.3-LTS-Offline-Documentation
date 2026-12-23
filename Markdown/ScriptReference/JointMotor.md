---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/JointMotor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/JointMotor.html"
source_sha256: bbb6f453127bc9cdf6476970e9d06885072f3b2a73c4cfdaea089e7a0f35b277
---

# JointMotor

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

The JointMotor is used to motorize a joint.

For example the [HingeJoint](HingeJoint.md) can be told to rotate at a given speed and force.
The joint will then attempt to reach the velocity with the given maximum force.  
Additional resources: [HingeJoint](HingeJoint.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        HingeJoint hinge = GetComponent<HingeJoint>();

        // Make the hinge motor rotate with 90 degrees per second and a strong force.
        JointMotor motor = hinge.motor;
        motor.force = 100;
        motor.targetVelocity = 90;
        motor.freeSpin = false;
        hinge.motor = motor;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [force](JointMotor-force.md) | The motor will apply a force. |
| [freeSpin](JointMotor-freeSpin.md) | If freeSpin is enabled the motor will only accelerate but never slow down. |
| [targetVelocity](JointMotor-targetVelocity.md) | The motor will apply a force up to force to achieve targetVelocity. |
