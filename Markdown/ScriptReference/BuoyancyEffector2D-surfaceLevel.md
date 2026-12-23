---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D-surfaceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D-surfaceLevel.html"
source_sha256: 7aacb42ae2094f93f4dc52970905ae2265f1c6a0430f5b9c5844add80c827b5c
---

# [BuoyancyEffector2D](BuoyancyEffector2D.md).surfaceLevel

## Declaration

```csharp
public float surfaceLevel;
```

### Description

Defines an arbitrary horizontal line that represents the fluid surface level.

The [Collider2D](Collider2D.md) used by the effector only defines the overall area of effect for the buoyancy forces, but not the actual surface level of the fluid. Any 2D colliders that overlap this area of effect are then tested against the surface level. The surface level is a line which is used to determine if the [Collider2D](Collider2D.md) is submerged, not submerged or partially submerged. Anything below this line is submerged, anything above this line isn't submerged and anything overlapping this line is partially submerged.  
  
The surface level is defined as a line that extends to infinity along the X-axis and can be configured to by in any position along the Y-axis i.e the surface can be increased or decreased along the Y-axis. In effect, the surface can be raised or lowered to produce filling or draining fluid effects or simply left at a fixed position.  
  
Typical usage is to use a single effector and associated [Collider2D](Collider2D.md), most likely a [BoxCollider2D](BoxCollider2D.md) however you are not limited to this and can use any number or type of [Collider2D](Collider2D.md) to define the potential buoyancy area(s) but again, the actual surface level is defined by this property.  
  
Rotating the [GameObject](GameObject.md) will not cause the surface level to rotate as it is defined as a world-space line. This greatly simplifies the intersection calculations and keeps performance high.  
  
The surface level scales with [Transform](Transform.md) scale in the Y-axis so you can set the surface level relative to effector colliders and it will keep its relative position when scaling.  
  
Additional resources: ::Collider2D::usedByEffector.
