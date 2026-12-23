---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/collider/composite-collider/combine-colliders-composite-collider-2d.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/collider/composite-collider/combine-colliders-composite-collider-2d.html"
source_sha256: da95cb672739bd1bf3fca1c69387174ac7601b2945c3ac07b1245a132d43e6af
---

# Combine Colliders with the Composite Collider 2D

All the supported Collider components have the [Composite Operation](../../../../ScriptReference/Collider2D.CompositeOperation.md) property, which allows them be composed into a single Collider with the Composite Collider 2D. These Colliders must also be attached to the same [Rigidbody 2D](../../rigidbody/introduction-to-rigidbody-2d.md) as the Composite Collider 2D. When you select a **Composite Operation**, other properties disappear from that Collider, as they are now controlled by the Composite Collider 2D.

Refer to the [CompositeCollider2D](../../../../ScriptReference/CompositeCollider2D.md) API documentation for more information about scripting with the Composite Collider 2D.
