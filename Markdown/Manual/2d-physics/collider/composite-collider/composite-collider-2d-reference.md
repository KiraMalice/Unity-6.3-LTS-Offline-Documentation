---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/collider/composite-collider/composite-collider-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/collider/composite-collider/composite-collider-2d-reference.html"
source_sha256: 738c87a14cbf8e540b377954f3b5ce3d4ea1cf075dde9e2faf792a83ac866e8f
---

# Composite Collider 2D component reference

The Composite Collider 2D component is a [Collider 2D](../collider-2d-landing.md) that interacts with the 2D physics system. Unlike most colliders, it doesn’t have an inherent shape. Instead, it merges the shapes of any [Box Collider 2D](../box-collider-2d-reference.md), [Polygon Collider 2D](../polygon-collider-2d-reference.md), [Circle Collider 2D](../circle-collider-2d-reference.md) or [Capsule Collider 2D](../capsule-collider/capsule-collider-2d-reference.md) that it’s set to use. The Composite Collider 2D component uses the vertices (geometry) from any of these colliders, and merges them together into new geometry controlled by the Composite Collider 2D component itself.

| **Property** | **Function** |
| --- | --- |
| **Material** | Select the [Physics Material 2D](../../physics-material-2d-reference.md) that determines properties of collisions, such as friction and bounce. |
| **Is Trigger** | Enable this if you want the collider to behave as a trigger. The physics system ignores the collider when you enable this option. |
| **Used By Effector** | Enable this if you want an attached Effector 2D component to use the collider. |
| **Offset** | Set the local offset values of the collider geometry. |
| **Geometry Type** | Select the type of geometry to merge the vertices of the selected colliders into. Select either **Outlines** or **Polygons** from the dropdown menu. |
| **Outlines** | Select this to produce a collider with hollow outlines, identical to an [Edge Collider 2D](../edge-collider-2d-reference.md). |
| **Polygons** | Select this to produce a collider with solid polygons, identical to a [Polygon Collider 2D](../polygon-collider-2d-reference.md). |
| **Use Delaunay Mesh** | Enables Unity using a Delaunay triangulation algorithm to generate the collision shapes. Enabling this property can improve collision shapes for complex shapes, but can reduce performance. |
| **Generation Type** | Select the geometry generation method used when either the Composite Collider 2D component changes, or when any of the colliders composing it change. |
| **Synchronous** | Select this to have Unity immediately generate new geometry when making a change to the Composite Collider 2D component or to any of the colliders composing it. |
| **Manual** | Select this to have Unity generate geometry only when you request it. To request generation, either call the [CompositeCollider2D.GenerateGeometry](../../../../ScriptReference/CompositeCollider2D.GenerateGeometry.md) scripting API, or select **Regenerate Geometry** in the **Inspector** window. |
| **Vertex Distance** | Set a value for the minimum spacing allowed for any vertices gathered from the combined colliders. Unity removes any vertex closer than this limit. This allows control over the effective resolution of the vertex compositing. |
| **Offset Distance** | Set the value to offset vertices when compositing multiple physics shapes. Unity combines any vertices between physics shapes within this distance value. **Note**: It’s recommended to not set this value higher than 1% of the Sprite’s length, as this can result in loss of detail when too many vertices combine together. |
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

CompositeCollider2D
