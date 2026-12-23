---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClothSphereColliderPair.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClothSphereColliderPair.html"
source_sha256: 434ea83cd5d301b585dcc3c935d9eec44ac78c9ee4a614250defbcecb3911cc7
---

# ClothSphereColliderPair

struct in
UnityEngine

/

Implemented in:[UnityEngine.ClothModule](UnityEngine.ClothModule.md)

## Declaration

```csharp

```

### Description

A pair of SphereColliders used to define shapes for Cloth objects to collide against.

A ClothSphereColliderPair can contain either a single valid SphereCollider instance (with the second one being null), or a pair of two SphereColliders. In the former cases the ClothSphereColliderPair just represents a single SphereCollider for the cloth to collide against. In the latter case, it represents a conic capsule shape defined by the two spheres, and the cone connecting the two. Conic capsule shapes are useful for modelling limbs of a character.  
  
Select the cloth object to see a visualization of Cloth colliders shapes in the Scene view.

### Properties

| Property | Description |
| --- | --- |
| [first](ClothSphereColliderPair-first.md) | The first SphereCollider of a ClothSphereColliderPair. |
| [second](ClothSphereColliderPair-second.md) | The second SphereCollider of a ClothSphereColliderPair. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ClothSphereColliderPair](ClothSphereColliderPair-ctor.md) | Creates a ClothSphereColliderPair. If only one SphereCollider is given, the ClothSphereColliderPair will define a simple sphere. If two SphereColliders are given, the ClothSphereColliderPair defines a conic capsule shape, composed of the two spheres and the cone connecting the two. |
