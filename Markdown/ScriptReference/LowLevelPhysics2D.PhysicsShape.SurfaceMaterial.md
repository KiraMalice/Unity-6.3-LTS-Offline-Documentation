---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.html"
source_sha256: 9e9554ecd6efbaa10b061855f2da7661f0458d693804b1cd6dffd3ecbe37fcbd
---

# SurfaceMaterial

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Defines the dynamics of a surface on a shape.

### Static Properties

| Property | Description |
| --- | --- |
| [Default](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.Default.md) | Get the default surface material. |

### Properties

| Property | Description |
| --- | --- |
| [bounciness](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-bounciness.md) | The bounciness (coefficient of restitution) usually in the range [0, 1]. |
| [bouncinessMixing](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-bouncinessMixing.md) | Defines the method used when mixing the bounciness values of two shapes to form a contact. |
| [bouncinessPriority](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-bouncinessPriority.md) | The priority for mixing the PhysicsShape.bounciness properties when two shapes come into contact. If the priority of one shape is higher than the other shape then the higher priority PhysicsShape.SurfaceMaterial.bouncinessMixing will be used. If the priority of both shapes are the same then simply the higher enumeration value of MixingMode from both shapes will be used. |
| [customColor](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-customColor.md) | Custom debug draw color. Any color value other than (0,0,0,0) will be used to render the shape. This value is passed back when using the PhysicsWorld debug drawing. The alpha value here is always ignored. This is only used in the Unity Editor or in a Development Player. See UnityEngine.Color.clear and LowLevelPhysics2D.PhysicsWorld.Draw. |
| [friction](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-friction.md) | The Coulomb (dry) friction coefficient, usually in the range [0, 1]. |
| [frictionMixing](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-frictionMixing.md) | Defines the method used when mixing the friction values of two shapes to form a contact. |
| [frictionPriority](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-frictionPriority.md) | The priority for mixing the PhysicsShape.friction properties when two shapes come into contact. If the priority of one shape is higher than the other shape then the higher priority PhysicsShape.SurfaceMaterial.frictionMixing will be used. If the priority of both shapes are the same then simply the higher enumeration value of MixingMode from both shapes will be used. |
| [rollingResistance](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-rollingResistance.md) | The rolling resistance usually in the range [0, 1]. |
| [tangentSpeed](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-tangentSpeed.md) | The tangent (surface) speed. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsShape.SurfaceMaterial](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-ctor.md) | Create a default surface material. |
