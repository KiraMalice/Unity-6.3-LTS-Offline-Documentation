---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HingeJoint-useSpring.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HingeJoint-useSpring.html"
source_sha256: 067bda6f22fa2ed131923a93fb2d3971ac2c3444e1aad2f633a951ca98897b4d
---

# [HingeJoint](HingeJoint.md).useSpring

[Switch to Manual](../Manual/class-HingeJoint.md "Go to HingeJoint Component in the Manual")

## Declaration

```csharp
public bool useSpring;
```

### Description

Enables the joint's [spring](HingeJoint-spring.md). Disabled by default.

Additional resources: [JointSpring](JointSpring.md)  
  
Enabling the [motor](HingeJoint-motor.md) **overrides** the spring, given the spring was enabled. If the motor is again disabled the spring will be restored.
