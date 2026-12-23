---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/rigidbody-constant-force.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/rigidbody-constant-force.html"
source_sha256: 5390fb7468e2ef1ac6b31c76579f76f19befbecce00e50885e71778704b7231a
---

# Apply constant force to a Rigidbody

Apply a constant linear or rotational force to a Rigidbody.

To apply a constant linear or rotational force to a GameObject’s Rigidbody, add the Constant Force component (represented by the API class [`ConstantForce`](../ScriptReference/ConstantForce.md)) to your GameObject. Refer to [Constant Force component reference](class-ConstantForce.md) for details on how to configure the properties on the component.

Constant force isn’t the same as constant speed. When you apply a constant force, the speed of movement accelerates over time based on the value of the force. In real life, this acceleration continues indefinitely. By default in Unity’s physics simulation, linear acceleration continues indefinitely, and angular acceleration continues until the Rigidbody reaches a max velocity of 50 rad/s. You can change these maximum velocities in code with the properties [`Rigidbody.maxLinearVelocity`](../ScriptReference/Rigidbody-maxLinearVelocity.md) and [`Rigidbody.maxAngularVelocity`](../ScriptReference/Rigidbody-maxAngularVelocity.md).

## Prerequisites

- Rigidbody component attached to the GameObject.

## Configure constant forward acceleration

To make a GameObject constantly accelerate forward (for example, to make it behave like a rocket), follow these steps:

1. Add a Constant Force component to the GameObject.
2. On the Constant Force component, set the **Relative Force** z-axis to a positive value.
3. On the Rigidbody, disable **Use Gravity**. This ensures that gravitational force doesn’t affect the GameObject.
4. On the Rigidbody component, set the **Drag** property so that the Rigidbody doesn’t exceed your preferred maximum velocity. Higher drag values result in lower maximum velocities. Adjust and test the Drag value to get the effect you want.

## Additional resources

- [Introduction to Rigidbody physics](RigidbodiesOverview.md)
- [Apply interpolation to a Rigidbody](rigidbody-interpolation.md)
- [Rigidbody component reference](class-Rigidbody.md)
- [Constant Force component reference](class-ConstantForce.md)
