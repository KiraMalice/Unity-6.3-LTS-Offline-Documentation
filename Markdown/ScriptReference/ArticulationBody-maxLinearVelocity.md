---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-maxLinearVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-maxLinearVelocity.html"
source_sha256: f59ddfbf923887e6a797239eb88f3f63b7983095b215f286a65411f9107e1725
---

# [ArticulationBody](ArticulationBody.md).maxLinearVelocity

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public float maxLinearVelocity;
```

### Description

The maximum linear velocity of the articulation body measured in meters per second.

The linear velocity of articulation bodies is clamped to maxLinearVelocity to avoid numerical instability with fast moving bodies.
The maxLinearVelocity is applied to the body before the simulation step. This means that after the simulation frame, the linear velocity might exceed the set maximum. You can override this value per articulation body.
  
Unit of measurement - m/s (meters per second).
