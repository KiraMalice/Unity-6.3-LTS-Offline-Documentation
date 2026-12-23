---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/collider/edge-collider-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/collider/edge-collider-2d-reference.html"
source_sha256: ae72bde3e8933f1c414a06c4ff2f09a616284d1e6e3ab201008f7cd8967b6408
---

# Edge Collider 2D component reference

The Edge Collider 2D component is a [Collider 2D](collider-2d-landing.md) that interacts with the 2D physics system. The collider’s shape is an edge made of line segments that you can adjust to fit the shape of a sprite or any other shape. The collider’s start and end points don’t need to meet or enclose an area to function. Unlike the [Polygon Collider 2D](polygon-collider-2d-reference.md), they can form a straight line or other single edge shapes.

**Note**: Edge colliders can’t collide with other edge colliders, whatever their body type and trigger settings.

| **Property** | **Function** |
| --- | --- |
| **Edit Collider** | Select **Edit Collider** Edit Collider icon to make the collider outline editable. Refer to [Edit Collider mode reference](edit-collider-mode-reference.md) for the actions and shortcuts available when you enable **Edit Collider**. |
| **Material** | Select the [Physics Material 2D](../physics-material-2d-reference.md) that determines properties of collisions, such as friction and bounce. |
| **Is Trigger** | Enable this if you want the collider to behave as a trigger. The physics system ignores the collider when you enable this option. |
| **Used By Effector** | Enable this if you want an attached Effector 2D component to use the collider. |
| **Offset** | Set the local offset values of the collider geometry. |
| **Edge Radius** | Set a value that forms a radius around the edge of the collider. This results in a larger collider with rounded convex corners. The default value is 0 (no radius). |
| **Points** | Expand to view read-only information about the complexity of the generated Collider. |
| **Use Adjacent Start Point** | Enable this property to calculate the collision response using the **Adjacent Start Point** to form the collision normal when a collision occurs at the Edge Collider’s start point. |
| **Adjacent Start Point X/Y** | Set the x and y-coordinates of the **Adjacent Start Point**. |
| **Use Adjacent End Point** | Enable this property to calculate the collision response using the **Adjacent End Point** to form the collision normal when a collision occurs at the Edge Collider’s end point. |
| **Adjacent End Point X/Y** | Set the x and y-coordinates of the **Adjacent End Point**. |
| **Layer Overrides** | Expand for the layer override settings. |
| **Layer Override Priority** | Sets the decision priority when this collision shape collides with another collision shape. Refer to its [API](../../../ScriptReference/Collider2D-layerOverridePriority.md) documentation for more information. |
| **Include Layers** | Sets the layers this collision shape collides with. Refer to [`Collider2D-includeLayers`](../../../ScriptReference/Collider2D-includeLayers.md). |
| **Exclude Layers** | Sets the layers this collision shape doesn’t collide with. Refer to [`Collider2D-excludeLayers`](../../../ScriptReference/Collider2D-excludeLayers.md). |
| **Force Send Layers** | Sets the layers this collision shape sends forces to during collisions. Refer to [`Collider2D-forceSendLayers`](../../../ScriptReference/Collider2D-forceSendLayers.md). |
| **Force Receive Layers** | Sets the layers this collision shape can receive forces from during collisions. Refer to [`Collider2D-forceReceiveLayers`](../../../ScriptReference/Collider2D-forceReceiveLayers.md). |
| **Contact Capture Layers** | Sets the layers of other Collider 2D components to capture during collisions. Refer to [`Collider2D-contactCaptureLayers`](../../../ScriptReference/Collider2D-contactCaptureLayers.md). |
| **Callback Layers** | Sets the layers to report collisions or triggers with. Refer to [`Collider2D-callbackLayers`](../../../ScriptReference/Collider2D-callbackLayers.md). |

## Additional resources

- [Collider 2D API documentation](../../../ScriptReference/Collider2D.md)
- [Rigidbody 2D](../rigidbody/rigidbody-2d-landing.md)

EdgeCollider2D
