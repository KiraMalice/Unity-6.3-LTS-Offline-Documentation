---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/primitive-colliders-introduction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/primitive-colliders-introduction.html"
source_sha256: cf7e394742627c160cbb3b19ac2a5f8238b850038d918decbf14c073f2e3da1a
---

# Introduction to primitive collider shapes

Primitive colliders are the most computationally efficient shape of collider in Unity. They’re called “primitive” because they’re defined by simple geometric shapes such as boxes, spheres, and capsules. Each primitive collider matches one of the built-in [Primitive Objects](PrimitiveObjects.md).

Primitive colliders are usually not the best option for complex objects, irregular shapes, wheels, or Terrain collision. For colliders with more complex collider shapes, refer to [Mesh colliders](mesh-colliders.md), [Terrain colliders](terrain-colliders.md), and [Wheel colliders](wheel-colliders.md).

## Types of primitive collider shapes

There are three primitive collider shapes in Unity:

- [Box collider](class-BoxCollider.md): A rectangular box-shaped collider that’s suitable for most rectangular objects.
- [Sphere collider](class-SphereCollider.md): A spherical collider that’s suitable for most circular objects.
- [Capsule collider](class-CapsuleCollider.md): A cylindrical collider that’s suitable for objects that have a cylindrical shape, or to round out the collision edges on sharp corners. Capsule colliders are also useful for player and non-player characters.

## Limitations of primitive colliders

Primitive colliders are efficient, but they have limitations. For example, you can’t change or deform their shape, only their scale. Primitive colliders, unlike mesh colliders, have fixed shapes and aren’t made up of triangles.

Note that the **Physics Debug** window displays a triangle-based mesh on primitive colliders. However, this mesh is for visualization purposes only and doesn’t reflect the collider’s construction. For more information, refer to [Physics Debug window reference](PhysicsDebugVisualization.md).

If you need a collider that fits a complex shape but doesn’t require precise collision, use primitive colliders to create a [compound collider](compound-colliders.md). A compound collider combines multiple primitive colliders arranged to approximate the desired shape.

## Additional resources

- [Primitive Objects](PrimitiveObjects.md)
- [Collider shapes](collider-shapes.md)
- [Physics Debug window reference](PhysicsDebugVisualization.md)
