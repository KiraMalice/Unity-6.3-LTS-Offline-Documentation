---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/rigidbody/body-types/kinematic/kinematic-body-type-fundamentals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/rigidbody/body-types/kinematic/kinematic-body-type-fundamentals.html"
source_sha256: 899084f19d94057357d3947c78ecd5a2754954d4334063231ea7d7921dddc97b
---

# Kinematic Body Type fundamentals

The Kinematic **Body Type** Rigidbody 2D is designed to move under simulation, but only under very explicit user control. While a [Dynamic](../dynamic/dynamic-body-type-reference.md) Rigidbody 2D is affected by gravity and forces, a Kinematic Rigidbody 2D is not. Because of this, the Kinematic Rigidbody 2D has a lower demand on system resources than a Dynamic Rigidbody 2D, allowing it to be simulated faster.

To reposition a Kinematic Rigidbody 2D, it must be repositioned explicitly via [Rigidbody2D.MovePosition](../../../../../ScriptReference/Rigidbody2D.MovePosition.md) or [Rigidbody2D.MoveRotation](../../../../../ScriptReference/Rigidbody2D.MoveRotation.md). Use physics queries to detect collisions, and scripts to decide where and how the Rigidbody 2D should move.

A Kinematic Rigidbody 2D can still move via its velocity, but the velocity is not affected by forces or gravity. A Kinematic Rigidbody 2D does not collide with other Kinematic Rigidbody 2Ds or with Static Rigidbody 2Ds and will only collide with Dynamic Rigidbody 2Ds.
