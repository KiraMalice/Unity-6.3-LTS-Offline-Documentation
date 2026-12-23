---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelHit.html"
source_sha256: 916a93fdef309fbe42906a458d7e20ac6e2e6e9ca1169faa3785958dd2456c60
---

# WheelHit

struct in
UnityEngine

/

Implemented in:[UnityEngine.VehiclesModule](UnityEngine.VehiclesModule.md)

## Declaration

```csharp

```

### Description

Contact information for the wheel, reported by [WheelCollider](WheelCollider.md).

Friction for the [WheelCollider](WheelCollider.md) is computed separately from the rest of the physics, using
a slip based tire friction model. This allows for more realistic behaviour, but makes
wheel colliders ignore standard [PhysicsMaterial](PhysicsMaterial.md) settings.  
  
The way to simulate different ground materials is to query [WheelCollider](WheelCollider.md) for its collision
information (see [WheelCollider.GetGroundHit](WheelCollider.GetGroundHit.md)). Usually, you get the other collider the wheel
is hitting, and modify the wheel's [WheelCollider.forwardFriction](WheelCollider-forwardFriction.md) and [WheelCollider.sidewaysFriction](WheelCollider-sidewaysFriction.md)
based on the physics material of the ground.  
  
The other members of the WheelHit structure are usually queried for information purposes or special
effects. For example, a "slipping tire" sound can be played if [forwardSlip](WheelHit-forwardSlip.md) or [sidewaysSlip](WheelHit-sidewaysSlip.md)
exceed some threshold.  
  
Additional resources: [WheelCollider.GetGroundHit](WheelCollider.GetGroundHit.md).

### Properties

| Property | Description |
| --- | --- |
| [collider](WheelHit-collider.md) | The other Collider the wheel is hitting. |
| [force](WheelHit-force.md) | The magnitude of the force being applied for the contact. |
| [forwardDir](WheelHit-forwardDir.md) | The direction the wheel is pointing in. |
| [forwardSlip](WheelHit-forwardSlip.md) | Tire slip in the rolling direction. Acceleration slip is negative, braking slip is positive. |
| [normal](WheelHit-normal.md) | The normal at the point of contact. |
| [point](WheelHit-point.md) | The point of contact between the wheel and the ground. |
| [sidewaysDir](WheelHit-sidewaysDir.md) | The sideways direction of the wheel. |
| [sidewaysSlip](WheelHit-sidewaysSlip.md) | Tire slip in the sideways direction. |
