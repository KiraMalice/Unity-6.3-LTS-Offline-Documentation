---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/rigidbody-physics-section.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/rigidbody-physics-section.html"
source_sha256: cf1f0a30690715c32d612797c697fb485ce264f449ed396248979c0cb5cdca59
---

# Rigidbody physics

In physics simulation, [rigid bodies](https://docs.nvidia.com/gameworks/content/gameworkslibrary/physx/guide/Manual/RigidBodyOverview.html) give GameObjects physics-based behavior such as movement, gravity, and collision.

In Unity, you can configure rigid bodies with the [`Rigidbody`](../ScriptReference/Rigidbody.md) class, or the corresponding [Rigidbody](class-Rigidbody.md) component.

| **Topic** | **Description** |
| --- | --- |
| [Introduction to Rigidbody physics](RigidbodiesOverview.md) | Understand the concepts and fundamental behaviors of the Rigidbody class and component. |
| [Configure Rigidbody colliders](rigidbody-configure-colliders.md) | Configure colliders so the physics system can accurately detect collisions. |
| [Apply constant force to a Rigidbody](rigidbody-constant-force.md) | Apply a constant linear or rotational force to a Rigidbody GameObject. |
| [Apply interpolation to a Rigidbody](rigidbody-interpolation.md) | Smooth Rigidbody movement that appears jittery at runtime. |
| [Rigidbody component reference](class-Rigidbody.md) | Reference page for the Rigidbody component. |
| [Constant Force component reference](class-ConstantForce.md) | Reference page for the Constant Force component. |

## Additional resources

- [Use Rigidbody sleeping to improve physics performance](physics-optimization-cpu-rigidbody-sleeping.md)
- [Adjust Rigidbody component solver iterations](physics-optimization-cpu-rigidbody-solver.md)
- [Optimize Rigidbody component collision detection modes](physics-optimization-cpu-rigidbody-collision-modes.md)
- [Nvidia: PhysX Rigid Body overview](https://docs.nvidia.com/gameworks/content/gameworkslibrary/physx/guide/Manual/RigidBodyOverview.html)
