---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChainDefinition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChainDefinition.html"
source_sha256: f52e4e2a1cd53dc9b8c30d4a9445210d5acc700993975313bdfc3d909d6f0d6e
---

# PhysicsChainDefinition

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

A [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md) definition used to specify the chain of vertices that will produce multiple [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md) shape types.
Additionally, non-geometric properties can be specified here.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultDefinition](LowLevelPhysics2D.PhysicsChainDefinition-defaultDefinition.md) | Get a default PhysicsChain definition. |

### Properties

| Property | Description |
| --- | --- |
| [contactFilter](LowLevelPhysics2D.PhysicsChainDefinition-contactFilter.md) | The contact filter used to control which contacts this shape can participate in. |
| [isLoop](LowLevelPhysics2D.PhysicsChainDefinition-isLoop.md) | Indicates a closed chain formed by connecting the first and last vertices specified. When enabled, no ghost vertices should be defined in the ChainGeometry.vertices with all being used to define ChainSegmentGeometry with the ghost vertices being calculated automatically to force a closed loop. When disabled, the ChainGeometry.vertices should define ChainSegmentGeometry.ghost1 as the first vertex followed by at least two vertices or more defining the subsequent edges and finally a ChainSegmentGeometry.ghost2 vertex, therefore there must be at least 4 vertices. |
| [surfaceMaterial](LowLevelPhysics2D.PhysicsChainDefinition-surfaceMaterial.md) | The surface material for the shape comprising of many properties such as friction, bounciness, rolling resistance etc. |
| [triggerEvents](LowLevelPhysics2D.PhysicsChainDefinition-triggerEvents.md) | Controls whether this chain produces trigger events which can be retrieved after the simulation has completed. This applies to triggers and non-triggers alike. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsChainDefinition](LowLevelPhysics2D.PhysicsChainDefinition-ctor.md) | Create a default PhysicsChain definition. |
