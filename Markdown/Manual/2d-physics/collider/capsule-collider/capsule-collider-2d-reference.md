---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/2d-physics/collider/capsule-collider/capsule-collider-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/2d-physics/collider/capsule-collider/capsule-collider-2d-reference.html"
source_sha256: e200597053172931e9eba68570837639d36dad7fffc039952835bab62c624298
---

# Capsule Collider 2D component reference

The Capsule Collider 2D component is a [Collider 2D](../collider-2d-landing.md) that interacts with the 2D physics system. The capsule shape of the collider, with its smooth, round circumference and absence of vertex corners, allows for smoother movement along other colliders, preventing snagging on sharp corners.

**Note**: The capsule shape of the collider is solid and not hollow. Unity regards any other colliders that are inside the collider to be in constant contact with it. The colliders inside are gradually forced out of the collision shape over time.

| **Property** | **Function** |
| --- | --- |
| **Material** | Select the [Physics Material 2D](../../physics-material-2d-reference.md) that determines properties of collisions, such as friction and bounce. |
| **Is Trigger** | Enable this if you want the collider to behave as a trigger. The physics system ignores the collider when you enable this option. |
| **Used By Effector** | Enable this if you want an attached Effector 2D component to use the collider. |
| **Composite Operation** | If a [Composite Collider 2D](../composite-collider/composite-collider-2d-reference.md) component is attached to the same GameObject, sets how the component combines the collision shapes. The options are:  - **None**: Doesn’t combine the collision shapes. - **Merge**: Combines the collision shapes. - **Intersect**: Creates a collision shape from the overlapping area of the collision shapes. - **Difference**: Creates a collision shape from the non-overlapping area of the collision shapes. - **Flip**: Creates a collision shape from the non-overlapping area of the collision shapes, but also includes the area outside the collision shapes.  **Note**: When you set the value to an option other than **None**, the Composite Collider 2D component controls the following properties: **Material**, **Is Trigger**, and **Used By Effector**. |
| **Offset** | Set the local offset values of the collider geometry. |
| **Size** | Set the x and y values to define the size of the box region that the collider fills. |
| **Direction** | Select the orientation of the collider. This determines the position and orientation of the curved ends of the collider shape. Refer to [Configure Capsule Collider 2D](configure-capsule-collider-2d.md) for more details. |
| **Vertical** | Select this to orient the ends of the collider shape upwards and downwards. |
| **Horizontal** | Select this to orient the ends of the collider shape left and right. |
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

CapsuleCollider2D
