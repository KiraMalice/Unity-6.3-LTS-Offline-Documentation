---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/collider/box-collider-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/collider/box-collider-2d-reference.html"
source_sha256: 099273620a59b49df44f5be8fbd8aa2152dc218b98e69c0151504530f0613b31
---

# Box Collider 2D component reference

The Box Collider 2D component is a [Collider 2D](collider-2d-landing.md) that interacts with the 2D physics system for collision detection. This collider is a rectangle with a defined position, width, and height in the local coordinate space of a sprite. Adjust the component properties to change the shape and behavior of the collider.

**Note**: The selection rectangle is axis-aligned, with its edges parallel to the x or y axes of local space.

| **Property** | **Function** |
| --- | --- |
| **Material** | Select the [Physics Material 2D](../physics-material-2d-reference.md) that determines properties of collisions, such as friction and bounce. |
| **Is Trigger** | Enable this if you want the collider to behave as a trigger. The physics system ignores the collider when you enable this option. |
| **Used By Effector** | Enable this if you want an attached Effector 2D component to use the collider. |
| **Composite Operation** | If a [Composite Collider 2D](composite-collider/composite-collider-2d-reference.md) component is attached to the same GameObject, sets how the component combines the collision shapes. The options are:  - **None**: Doesn’t combine the collision shapes. - **Merge**: Combines the collision shapes. - **Intersect**: Creates a collision shape from the overlapping area of the collision shapes. - **Difference**: Creates a collision shape from the non-overlapping area of the collision shapes. - **Flip**: Creates a collision shape from the non-overlapping area of the collision shapes, but also includes the area outside the collision shapes.  **Note**: When you set the value to an option other than **None**, the Composite Collider 2D component controls the following properties: **Material**, **Is Trigger**, **Used By Effector**, and **Edge Radius**. |
| **Auto Tiling** | Enable this if the [Sprite Renderer](../../sprite/renderer/sprite-renderer-reference.md) component for the selected Sprite has the **Draw Mode** set to **Tiled**. This enables automatic updates to the shape of the [Collider 2D](collider-2d-landing.md), allowing the shape to automatically readjust when the Sprite’s dimensions change. If you don’t enable **Auto Tiling**, the Collider 2D geometry doesn’t automatically repeat. |
| **Offset** | Set the local offset values of the collider geometry. |
| **Size** | Set the size of the box in local space units. |
| **Edge Radius** | Set a value that forms a radius around the edge of the collider. This results in a larger collider with rounded convex corners. The default value is 0 (no radius). |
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

BoxCollider2D
