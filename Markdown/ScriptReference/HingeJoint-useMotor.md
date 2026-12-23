---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HingeJoint-useMotor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HingeJoint-useMotor.html"
source_sha256: 32a4d14a9f511b3bde8b9e91a55c703baa0db487a98c34f04fe8fa6a30639567
---

# [HingeJoint](HingeJoint.md).useMotor

[Switch to Manual](../Manual/class-HingeJoint.md "Go to HingeJoint Component in the Manual")

## Declaration

```csharp
public bool useMotor;
```

### Description

Enables the joint's [motor](HingeJoint-motor.md). Disabled by default.

Additional resources: [JointMotor](JointMotor.md)  
  
Enabling the motor **overrides** the [spring](HingeJoint-spring.md), given the spring was enabled. If the motor is again disabled the spring will be restored.
