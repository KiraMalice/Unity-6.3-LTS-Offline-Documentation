---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/tilemaps/work-with-tilemaps/tilemap-collider-2d-reference.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/tilemaps/work-with-tilemaps/tilemap-collider-2d-reference.html"
source_sha256: 89d8407807805195fffec22589af8a073340fca0ecdeaf6b364703421bf5663f
---

# Tilemap Collider 2D component reference

Explore the properties you can use to generate collision shapes for the tiles on a tilemap. For more information, refer to [Enable collision detection for tiles](tilemap-collider-2d.md).

## Properties

| **Property** | **Description** |
| --- | --- |
| **Max Tile Change Count** | Sets the maximum number of changes you can make in a tilemap before Unity regenerates all the collision shapes. The default value is 1000. Decrease this value to regenerate all the collision shapes more often, which can improve performance if you change lots of tiles frequently. |
| **Extrusion Factor** | Sets how far to extend the collision shape of each tile, in units. This property is available only if you attach a Composite Collider 2D component to the same GameObject, and set **Composite Operation** to an option other than **None**. Use this property to bring collision shapes to within the **Vertex Distance** property of the Composite Collider 2D component, so the component combines the shapes. |
| **Use Delaunay Mesh** | Enables Unity using a Delaunay triangulation algorithm to generate the collision shapes. Enabling this property can improve collision shapes for tiles with complex shapes, but can reduce performance. |
| **Material** | Sets the [2D physics material](../../2d-physics/physics-material-2d-reference.md) that determines the behavior of collisions, such as friction and bounce. |
| **Is Trigger** | Enables the shape going through other shapes without generating a collision response. Instead, the shape generates a trigger event when another shape overlaps. |
| **Used by Effector** | Allows an [Effector 2D component](../../2d-physics/effectors/effectors-2d-landing.md) attached to the same GameObject to affect collisions. |
| **Composite Operation** | If a [Composite Collider 2D](../../2d-physics/collider/composite-collider/composite-collider-2d-reference.md) component is attached to the same GameObject, sets how the component combines the collision shapes of the tiles. The options are:  - **None**: Doesn’t combine the collision shapes. - **Merge:** Combines the collision shapes. - **Intersect:** Creates a collision shape from the overlapping area of the collision shapes. - **Difference:** Creates a collision shape from the non-overlapping area of the collision shapes. - **Flip**: Creates a collision shape from the non-overlapping area of the collision shapes, but also includes the area outside the collision shapes.  **Note:** When you set the value to an option other than **None**, the Composite Collider 2D component controls the following properties: **Material**, **Is Trigger**, and **Used By Effector**. |
| **Composite Order** | Sets when Unity calculates the combined collision shapes, relative to other Composite Collider 2D components. Unity calculates in numerical order, so it calculates colliders with lower values first. This property is available only if you set **Composite Operation** to a value other than **None**. |
| **Offset** | Offsets the position of the collision shapes from the tile positions, in units. |

## Layer Overrides

| **Property** | **Description** |
| --- | --- |
| **Layer Override Priority** | Sets the decision priority when this collision shape collides with another collision shape. Refer to [`Collider2D-layerOverridePriority`](../../../ScriptReference/Collider2D-layerOverridePriority.md). |
| **Include Layers** | Sets the layers this collision shape collides with. Refer to [`Collider2D-includeLayers`](../../../ScriptReference/Collider2D-includeLayers.md). |
| **Exclude Layers** | Sets the layers this collision shape doesn’t collide with. Refer to [`Collider2D-excludeLayers`](../../../ScriptReference/Collider2D-excludeLayers.md). |
| **Force Send Layers** | Sets the layers this collision shape sends forces to during collisions. Refer to [`Collider2D-forceSendLayers`](../../../ScriptReference/Collider2D-forceSendLayers.md). |
| **Force Receive Layers** | Sets the layers this collision shape can receive forces from during collisions. Refer to [`Collider2D-forceReceiveLayers`](../../../ScriptReference/Collider2D-forceReceiveLayers.md). |
| **Contract Capture Layers** | Sets the layers of other Collider 2D components to capture during collisions. Refer to [`Collider2D-contactCaptureLayers`](../../../ScriptReference/Collider2D-contactCaptureLayers.md). |
| **Callback Layers** | Sets the layers to report collisions or triggers with. Refer to [`Collider2D-callbackLayers`](../../../ScriptReference/Collider2D-callbackLayers.md). |

## Info

| **Property** | **Sub-property** | **Description** |
| --- | --- | --- |
| **Attached Body** | N/A | The Rigidbody 2D component attached to the same GameObject as this component. |
| **Shape Count** | N/A | The number of individual shapes in the collider. |
| **Material** | N/A | The properties of the 2D physics material set in **Material**. |
| N/A | **Friction** | The friction value of the 2D physics material. |
| N/A | **Bounciness** | The bounciness value of the 2D physics material. |
| N/A | **Friction Combine** | The friction combine setting of the 2D physics material. |
| N/A | **Bounciness Combine** | The bounce combine setting of the 2D physics material. |
| **Bounds** | N/A | The boundary of the collider. |
| N/A | **Center** | The center of the collider in world space. |
| N/A | **Extents** | The size of the collider in world space. |

For more information about the properties of a 2D physics material, refer to [Physics Material 2D reference](../../2d-physics/physics-material-2d-reference.md).

## Additional resources

- [Physics 2D Reference](../../2d-physics/2d-physics.md)
- [Collider 2D](../../2d-physics/collider/collider-2d-landing.md)
- [Composite Collider 2D](../../2d-physics/collider/composite-collider/composite-collider-2d-reference.md)
