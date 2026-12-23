---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-maxLinearVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-maxLinearVelocity.html"
source_sha256: eb05a11df39219d73e0c688700e82c54dfb654cba1a15a0e43139f04270b259f
---

# [Rigidbody](Rigidbody.md).maxLinearVelocity

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public float maxLinearVelocity;
```

### Description

The maximum linear velocity of the rigidbody measured in meters per second.

The linear velocity of Rigidbody components is clamped to maxLinearVelocity to avoid numerical instability with fast moving bodies.
The maxLinearVelocity is applied to the body before the simulation step. This means that after the simulation frame, the linear velocity might exceed the set maximum. You can override this value per Rigidbody.
