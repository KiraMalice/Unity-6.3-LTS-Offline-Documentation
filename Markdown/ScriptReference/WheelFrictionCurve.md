---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelFrictionCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelFrictionCurve.html"
source_sha256: e9c13ce0c8bfafbc2f0f6131bc4600451886dff767cdd3e7f938f9047845255c
---

# WheelFrictionCurve

struct in
UnityEngine

/

Implemented in:[UnityEngine.PhysicsModule](UnityEngine.PhysicsModule.md)

## Declaration

```csharp

```

### Description

WheelFrictionCurve is used by the [WheelCollider](WheelCollider.md) to describe friction properties of the wheel tire.

The curve takes a measure of tire slip as an input and gives a force as output. The curve is approximated by
a two-piece spline. The first section goes from *(0,0)* to *(extremumSlip,extremumValue)*, at which
point the curve's tangent is zero. The second section goes from *(extremumSlip,extremumValue)*
to *(asymptoteSlip,asymptoteValue)*, where curve's tangent is again zero:  
  
![](../../StaticFiles/ScriptRefImages/WheelFrictionCurve.png)  
  
In the previous image a graph displays the wheel slip curve with force on the y-axis and slip on the x-axis. Force increases as slip increases up to the extremum point, after which force declines as slip increases up to the asymptote point. Beyond the asymptote the curve becomes a flat line as additional slip gives no further change in force.  
  
Wheel collider computes friction separately from the rest of physics engine, using a slip based
friction model. It separates the overall friction force into a "forwards" component (in the
direction of rolling, and responsible for acceleration and braking) and "sideways" component
(orthogonal to rolling, responsible for keeping the car oriented). Tire friction is described
separately in these directions using [WheelCollider.forwardFriction](WheelCollider-forwardFriction.md) and [WheelCollider.sidewaysFriction](WheelCollider-sidewaysFriction.md).
In both directions it is first determined how much the tire is slipping (what is the speed difference between
the rubber and the road). Then this slip value is used to find out tire force exerted on the contact.  
  
The property of real tires is that for low slip they can exert high forces as the rubber compensates
for the slip by stretching. Later when the slip gets really high, the forces are reduced as the tire
starts to slide or spin. Thus tire friction curves have a shape like in the image above.  
  
Because the friction for the tires is computed separately, the [PhysicsMaterial](PhysicsMaterial.md) of the ground
does not affect the wheels. Simulation of different road materials is done by changing
the [WheelCollider.forwardFriction](WheelCollider-forwardFriction.md) and [WheelCollider.sidewaysFriction](WheelCollider-sidewaysFriction.md) of the wheel,
based on what material the wheel is hitting.  
  
Additional resources: [WheelCollider](WheelCollider.md), [WheelCollider.forwardFriction](WheelCollider-forwardFriction.md), [WheelCollider.sidewaysFriction](WheelCollider-sidewaysFriction.md).

### Properties

| Property | Description |
| --- | --- |
| [asymptoteSlip](WheelFrictionCurve-asymptoteSlip.md) | Asymptote point slip (default 0.5f/0.8f). |
| [asymptoteValue](WheelFrictionCurve-asymptoteValue.md) | Force at the asymptote slip (default 0.75f/0.5f). |
| [extremumSlip](WheelFrictionCurve-extremumSlip.md) | Extremum point slip (default 0.2f/0.4f). |
| [extremumValue](WheelFrictionCurve-extremumValue.md) | Force at the extremum slip (default 1). |
| [stiffness](WheelFrictionCurve-stiffness.md) | Multiplier for the extremumValue and asymptoteValue values (default 1). |
