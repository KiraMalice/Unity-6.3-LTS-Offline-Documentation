---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/2DLightProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/2DLightProperties.html"
source_sha256: 763b08426fa05eedff410e300f5c6156301004c17d8208d14c1907a3c27b926f
---

# Light 2D component reference for URP

Explore the properties and options you can use to customize the appearance and behavior of 2D lights in the Universal Render Pipeline (URP).

For more information about types of 2D light, refer to [Prepare your project for 2D lighting](create-light-2d).

| **Property** | **Description** |
| --- | --- |
| **Light Type** | Sets the type of the 2D light. The options are:  - **Spot** (): Emits light from a point in a specific direction with a cone-shaped area of effect. - **Freeform** (): Emits light as a custom polygon shape that you can edit. - **Sprite** (): Emits light in the shape of a sprite. - **Global** (): Lights all 2D GameObjects equally with no attenuation. You can only use one global light per blend style and sorting layer.  . |
| **Color** | Sets the color of the light. To select a color, select the swatch or the dropper. |
| **Intensity** | Set the brightness of the light. The default value is 1. If you set the value above 1, lights with a **Blend Style** of **Multiply** or **Multiply with Mask (R)** will brighten sprites beyond their original color. For more information, refer to [Configure a 2D light](2d-light-configure). |
| **Target sorting layers** | Sets the sorting layers that this light affects. For more information, refer to [2D renderer sorting](../2d-renderer-sorting.md). |

## Spot

These properties are available only if you set **Light Type** to **Spot**.

| **Property** | **Sub-property** | **Description** |
| --- | --- | --- |
| **Radius** | N/A | Sets the boundaries of the spot light. |
| N/A | **Inner** | Sets the radius inside which the light has maximum intensity. |
| N/A | **Outer** | Sets the radius where the light stops. The light intensity decreases between the inner and outer radius. |
| **Inner / Outer Spot Angle** | N/A | Set the angles of the light. Light within the inner and outer angles has the intensity specified by the **Radius** values. |
| **Falloff Strength** | N/A | Adjusts how quickly the light intensity decreases from the inner angle to the outer angle. |

## Freeform

These properties are available only if you set **Light Type** to **Freeform**.

| **Property** | **Description** |
| --- | --- |
| **Falloff** | Sets the falloff area of this light. The higher the falloff value, the larger area the falloff spans. |
| **Falloff Strength** | Sets how quickly the light intensity decreases. The higher the falloff strength, the softer the edge of the light. |
| **Edit Shape** | Edits the shape of the light in the Scene view. |
| **Position** | Sets the position of the selected point in the Scene view. This property is only available when you select a point in the Scene view while in **Edit Shape** mode. |

In **Edit Shape** mode, do the following:

- To move a point, select and drag it.
- To add a point, click on an edge.
- To delete a point, select the point then press the Delete key.
- To exit the editing mode, select **Edit Shape** again.

## Sprite

These properties are available only if you set **Light Type** to **Sprite**.

| **Property** | **Description** |
| --- | --- |
| **Sprite** | Selects the sprite asset that defines the shape of the light. |

## Blending

| **Property** | **Description** |
| --- | --- |
| **Blend Style** | Sets the method Unity uses to blend the light with the background. The default options are:  - **Multiply**: Multiplies the light with the background, which results in a darker color. - **Additive**: Adds the light to the background, which results in a brighter color. - **Multiply with Mask (R)**: Multiplies the light with the background, but only where the red value of the mask map of the sprite is greater than 0. - **Additive with Mask (R)**: Adds the light to the background, but only in areas where the red value of the mask map of the sprite is greater than 0.  To customize the blend styles, refer to [2D Renderer asset component reference](2DRendererData-overview.md).  For more information, refer to [Blend 2D lights](2d-light-blend-modes.md) and [Add a mask map or normal map to a sprite](SecondaryTextures.md). |
| **Light Order** | Sets the order Unity renders this light relative to other lights on the same sorting layer. Unity renders lights in numerical order. You can use negative values. This has the most effect on the appearance of blended Lights when you set **Overlap Operation** to **Alpha Blend**. This property has no effect if you set **Light Type** to **Global**. |
| **Overlap Operation** | Selects the method Unity uses to blend this light with other lights when they overlap. The options are:  - **Additive**: Adds the colors together so the lights blend. This is the default. - **Alpha Blend**: Uses the alpha value of the **Color** property to control the blending amount. If you set the alpha value to 0, Unity doesn’t blend the lights, so one completely overlaps the other.  For more information, refer to [Configure a 2D light](2d-light-configure). |

## Shadows

These properties aren’t available if you set **Light Type** to **Global**.

To enable the properties in this section, enable the **Shadows** checkbox.

| **Property** | **Description** |
| --- | --- |
| **Strength** | Sets the amount of light that GameObjects with Shadow Caster 2D components block. The value ranges from 0 to 1, where 0 means no light is blocked and 1 means all light is blocked. |
| **Softness** | Sets the softness of the edge of the shadow. |
| **Falloff Strength** | Sets how quickly the shadow intensity decreases. The higher the value, the softer the edge of the shadow. |

## Volumetric

These properties aren’t available if you set **Light Type** to **Global**.

To enable the properties in this section, enable the **Volumetric** checkbox.

| **Property** | **Description** |
| --- | --- |
| **Volumetric Intensity** | Sets the strength of the light in empty space. The value ranges from 0 to 1, where 0 means the light is invisible in empty space and 1 means the light is fully visible in empty space. |
| **Volumetric Shadow Strength** | Sets the amount of volumetric light that GameObjects with Shadow Caster 2D components block. The value ranges from 0 to 1, where 0 means no volumetric light is blocked and 1 means all volumetric light is blocked. |

## Normal Maps

These properties aren’t available if you set **Light Type** to **Global**.

| **Property** | **Description** |
| --- | --- |
| **Normal Map Quality** | Sets how accurately Unity calculates light when you use a normal map. The options are:  - **Disabled**: Unity doesn’t use the normal map to calculate lighting. - **Accurate**: Unity uses the normal map to calculate lighting with high accuracy. This option can reduce performance compared to **Fast**. - **Fast**: Unity uses the normal map to calculate lighting with lower accuracy than **Accurate**, which results in faster performance but can produce artefacts.  Smaller lights and larger distance values will reduce the difference between **Fast** and **Accurate**. For more information, refer to [Add a normal map or a mask map to a sprite](SecondaryTextures.md). |
| **Normal Map Distance** | Sets the distance between the light and the lit sprite, without moving the light or changing its intensity. For more information, refer to [Add a normal map or a mask map to a sprite](SecondaryTextures.md). |

## Additional resources

- [Create a 2D light in URP](2d-light-properties-explained.md)
- [Configure a 2D light in URP](2d-light-configure)
- [Light Blend Styles component reference for URP](LightBlendStyles)
