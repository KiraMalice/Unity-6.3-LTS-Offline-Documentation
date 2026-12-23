---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition.html"
source_sha256: a909db874b179de01e604c28984cd50b066c32eca3d49cf3391a58d8464474e8
---

# PhysicsShapeDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md) definition used to specify important initial properties.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsShapeDefinition-defaultDefinition.md) | Get a default PhysicsShape definition. |

### Properties

| Property | Description |
| --- | --- |
| [contactEvents](LowLevelPhysics2D.PhysicsShapeDefinition-contactEvents.md) | Controls whether this shape produces contact events which can be retrieved after the simulation has completed. This only applies to kinematic and dynamic bodies. A contact event is produced if either shapes involved have their contactEvents enabled. Changing this at run-time may lead to lost begin/end events. |
| [contactFilter](LowLevelPhysics2D.PhysicsShapeDefinition-contactFilter.md) | The contact filter used to control which contacts this shape can participate in. |
| [contactFilterCallbacks](LowLevelPhysics2D.PhysicsShapeDefinition-contactFilterCallbacks.md) | Controls whether this shape produces contact filter callbacks. A contact filter callback allows direct control over whether a contact will be created between a pair of shapes. This applies to both triggers and non-triggers but only with to Dynamic bodies These are relatively expensive so disabling them can provide a significant performance benefit. A contact filter callback will call the PhysicsShape.callbackTarget for both shapes involved if they implement IContactFilterCallback. |
| [density](LowLevelPhysics2D.PhysicsShapeDefinition-density.md) | The density, usually in kg/m^2, defaults to 1. This is not part of the surface material because this is for the interior of the shape, which may have other considerations, such as being hollow. |
| [hitEvents](LowLevelPhysics2D.PhysicsShapeDefinition-hitEvents.md) | Controls whether this shape produces hit events which can be retrieved after the simulation has completed. This only applies to kinematic and dynamic bodies. This is ignored for triggers. |
| [isTrigger](LowLevelPhysics2D.PhysicsShapeDefinition-isTrigger.md) | Enable/Disable being a trigger shape. A trigger shape generates overlap events but never generates a collision response. Triggers do not collide with other triggers and do not have continuous collision, instead, use a ray or shape cast for those scenarios. Triggers still contribute to the body mass if they have non-zero density. The default is false. |
| [moverData](LowLevelPhysics2D.PhysicsShapeDefinition-moverData.md) | The mover data used for the shape mover. |
| [preSolveCallbacks](LowLevelPhysics2D.PhysicsShapeDefinition-preSolveCallbacks.md) | Controls whether this shape produces pre-solve callbacks. This only applies to Dynamic bodies and is ignored for triggers. These are relatively expensive so disabling them can provide a significant performance benefit. A pre-solve callback will call the PhysicsShape.callbackTarget for both shapes involved if they implement IPreSolveCallback. |
| [startMassUpdate](LowLevelPhysics2D.PhysicsShapeDefinition-startMassUpdate.md) | Should the body update its mass properties when this shape is created. Disabling this improves performance when multiple shapes are being added to the same body. The mass of a body can then be explicitly updated by calling PhysicsBody.ApplyMassFromShapes See PhysicsShape.startMassUpdate. |
| [startStaticContacts](LowLevelPhysics2D.PhysicsShapeDefinition-startStaticContacts.md) | Normally shapes on Static bodies don't create contacts when they are added to the world. This overrides that behavior and causes contact creation. This significantly slows down Static body creation which can be important when there are many Static shapes. This is implicitly always true for Triggers, Dynamic bodies and Kinematic bodies. See PhysicsShape.startStaticContacts. |
| [surfaceMaterial](LowLevelPhysics2D.PhysicsShapeDefinition-surfaceMaterial.md) | The surface material for the shape comprising of many properties such as friction, bounciness, rolling resistance etc. |
| [triggerEvents](LowLevelPhysics2D.PhysicsShapeDefinition-triggerEvents.md) | Controls whether this shape produces trigger events which can be retrieved after the simulation has completed. A trigger event is only produced if both shapes involved have their triggerEvents enabled. This applies to triggers and non-triggers alike. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition-ctor.md) | Create a default PhysicsShape definition. |
