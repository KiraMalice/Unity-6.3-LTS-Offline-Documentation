---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HingeJoint-motor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HingeJoint-motor.html"
source_sha256: 438aa490e8704dcbea7474063a866b9f93edeff15e54349a8fa7291b04274da3
---

# [HingeJoint](HingeJoint.md).motor

[Switch to Manual](../Manual/class-HingeJoint.md "Go to HingeJoint Component in the Manual")

## Declaration

```csharp
public JointMotor motor;
```

### Description

The motor will apply a force up to a maximum force to achieve the target velocity in degrees per second.

The motor tries to reach [JointMotor.targetVelocity](JointMotor-targetVelocity.md) angular velocity in degrees per second.
The motor will only be able to reach `targetVelocity`, if [JointMotor.force](JointMotor-force.md) is sufficiently large.
If the joint is spinning faster than `targetVelocity` the motor will brake.
A negative `targetVelocity` will make the motor spin in the opposite direction.  
  
The `force` is the maximum torque the motor can exert. If it is zero the motor is disabled.  
  
The motor will brake when it is spinning faster than `targetVelocity` only, if [JointMotor.freeSpin](JointMotor-freeSpin.md) is false.
If `freeSpin` is true the motor will not brake.  
  
Additional resources: [useMotor](HingeJoint-useMotor.md), [JointMotor](JointMotor.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        var hinge = GetComponent<HingeJoint>();

        // Make the hinge motor rotate with 90 degrees per second and a strong force.
        var motor = hinge.motor;
        motor.force = 100;
        motor.targetVelocity = 90;
        motor.freeSpin = false;
        hinge.motor = motor;
        hinge.useMotor = true;
    }
}
```

Modifying the motor does **not** automatically enable the motor.  
  
Enabling the motor **overrides** the [spring](HingeJoint-spring.md), given the spring was enabled. If the motor is again disabled the spring will be restored.
