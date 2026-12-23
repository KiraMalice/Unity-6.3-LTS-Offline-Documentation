---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-maxAngularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-maxAngularVelocity.html"
source_sha256: 3683c8322aeddc894822ff592f90ace10e824cffe36d8baf0d8dbeb7b43c650d
---

# [Rigidbody](Rigidbody.md).maxAngularVelocity

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public float maxAngularVelocity;
```

### Description

The maximum angular velocity of the rigidbody measured in radians per second.

The angular velocity of rigidbodies is clamped to maxAngularVelocity to avoid numerical instability with fast rotating bodies. The maxAngularVelocity is applied to the body before the simulation step. This means that after the simulation frame, the angular velocity might exceed the set maximum. You can override this value per Rigidbody to enable faster rotations on objects such as wheels. The default value is 50. Accepted values are 0 or greater.
