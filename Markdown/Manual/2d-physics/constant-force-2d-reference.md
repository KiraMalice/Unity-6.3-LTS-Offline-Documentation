---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/constant-force-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/constant-force-2d-reference.html"
source_sha256: 9ec2cec2ebfc354611f34d2f358e21d608679e77ccd4c11cd8c366701d3caecb
---

# Constant Force 2D reference

**Constant Force 2D** is a quick utility for adding constant forces to a **Rigidbody 2D**. This works well for one-shot objects like rockets, if you want them to accelerate over time rather than starting with a large velocity.

Constant Force 2D applies both linear and torque (angular) forces continuously to the Rigidbody 2D, each time the physics engine updates at runtime.

## Properties

| **Property** | **Function** |
| --- | --- |
| **Force** | The linear force applied to the Rigidbody 2D at each physics update. |
| **Relative Force** | The linear force, relative to the Rigidbody 2D coordinate system, applied each physics update. |
| **Torque** | The torque applied to the Rigidbody 2D at each physics update. |

ConstantForce2D
