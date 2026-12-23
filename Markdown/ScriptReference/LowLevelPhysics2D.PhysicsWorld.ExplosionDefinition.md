---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition.html"
source_sha256: ba6e97474e8d1f41073971b9210110b54f8efa8f81fe8e78509b65fd258325ff
---

# ExplosionDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Used to define the parameters when using [PhysicsWorld.Explode](LowLevelPhysics2D.PhysicsWorld.Explode.md).

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition-defaultDefinition.md) | Create a default explode definition. |

### Properties

| Property | Description |
| --- | --- |
| [falloff](LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition-falloff.md) | The falloff distance beyond the radius. Impulse is reduced to zero at this distance. |
| [hitCategories](LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition-hitCategories.md) | The categories that will produce hits. |
| [impulsePerLength](LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition-impulsePerLength.md) | Impulse per unit length. This applies an impulse according to the shape perimeter that is facing the explosion. Explosions only apply to circles, capsules, and polygons. This may be negative for implosions. |
| [position](LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition-position.md) | The center of the explosion in world space. |
| [radius](LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition-radius.md) | The radius of the explosion. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsWorld.ExplosionDefinition](LowLevelPhysics2D.PhysicsWorld.ExplosionDefinition-ctor.md) | Create a default explode definition. |
