---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-maxAngularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-maxAngularVelocity.html"
source_sha256: d2e694767a9470471d233faed44661b2db723926d487f4f8c7f38c46fab50844
---

# [ArticulationBody](ArticulationBody.md).maxAngularVelocity

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public float maxAngularVelocity;
```

### Description

The maximum angular velocity of the articulation body measured in radians per second.

The angular velocity of articulation bodies is clamped to maxAngularVelocity to avoid numerical instability with fast rotating bodies.
The maxAngularVelocity is applied to the body before the simulation step. This means that after the simulation frame, the angular velocity might exceed the set maximum. You can override this value per articulation body to enable faster rotations on objects such as wheels.
The default value is 50. Accepted values are 0 or greater.
  
Unit of measurement - rad/s (radians per second).
