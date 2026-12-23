---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/collider/custom-collider/custom-collider-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/collider/custom-collider/custom-collider-2d-reference.html"
source_sha256: f3603bcb1232b19662e21ae241369d846c8a8d17ce8e1715d72c6d8e13232610
---

# Custom Collider 2D component reference

The Custom Collider 2D is a [Collider 2D](../collider-2d-landing.md) that interacts with the 2D physics system. Unlike other colliders, you don’t configure this collider in the Unity Editor, instead you configure the collider by assigning [PhysicsShape2D](../../../../ScriptReference/PhysicsShape2D.md) geometry to it via the [PhysicsShapeGroup2D](../../../../ScriptReference/PhysicsShapeGroup2D.md) API.

You can define the collider’s shape by adding, removing, and modifying the `PhysicsShape2D` shapes. Refer to the [PhysicsShape2D](../../../../ScriptReference/PhysicsShapeGroup2D.md) API documentation for more information. This also means that a Custom Collider 2D component can contain an unlimited number of low-level `PhysicsShape2D` and form any shape, or emulate other types of colliders.

| **Property** | **Function** |
| --- | --- |
| **Material** | Select the [Physics Material 2D](../../physics-material-2d-reference.md) that determines properties of collisions, such as friction and bounce. |
| **Is Trigger** | Enable this if you want the collider to behave as a trigger. The physics system ignores the collider when you enable this option. |
| **Used By Effector** | Enable this if you want an attached Effector 2D component to use the collider. |
| **Offset** | Set the local offset values of the collider geometry. |
| **Custom Shape Count** (Read only) | Indicates how many `PhysicsShape2D` shapes the collider is using. |
| **Custom Vertex Count** (Read only) | Indicates the total number of vertices across all `PhysicsShape2D` shapes in the collider. |
| **Layer Overrides** | Expand for the layer override settings. |
| **Layer Override Priority** | Sets the decision priority when this collision shape collides with another collision shape. Refer to its [API](../../../../ScriptReference/Collider2D-layerOverridePriority.md) documentation for more information. |
| **Include Layers** | Sets the layers this collision shape collides with. Refer to [`Collider2D-includeLayers`](../../../../ScriptReference/Collider2D-includeLayers.md). |
| **Exclude Layers** | Sets the layers this collision shape doesn’t collide with. Refer to [`Collider2D-excludeLayers`](../../../../ScriptReference/Collider2D-excludeLayers.md). |
| **Force Send Layers** | Sets the layers this collision shape sends forces to during collisions. Refer to [`Collider2D-forceSendLayers`](../../../../ScriptReference/Collider2D-forceSendLayers.md). |
| **Force Receive Layers** | Sets the layers this collision shape can receive forces from during collisions. Refer to [`Collider2D-forceReceiveLayers`](../../../../ScriptReference/Collider2D-forceReceiveLayers.md). |
| **Contact Capture Layers** | Sets the layers of other Collider 2D components to capture during collisions. Refer to [`Collider2D-contactCaptureLayers`](../../../../ScriptReference/Collider2D-contactCaptureLayers.md). |
| **Callback Layers** | Sets the layers to report collisions or triggers with. Refer to [`Collider2D-callbackLayers`](../../../../ScriptReference/Collider2D-callbackLayers.md). |

## Additional resources

- [Collider 2D API documentation](../../../../ScriptReference/Collider2D.md)
- [Rigidbody 2D](../../rigidbody/rigidbody-2d-landing.md)

CustomCollider2D
