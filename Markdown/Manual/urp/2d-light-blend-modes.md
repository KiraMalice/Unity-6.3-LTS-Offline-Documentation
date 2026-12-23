---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/2d-light-blend-modes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/2d-light-blend-modes.html"
source_sha256: 0b4cb4c2ce94beb1c31278f5411f319d352290fce96a67d1dd415bdfa16af61c
---

# Blend 2D lights

Change how a 2D light interacts with GameObjects and other 2D lights.

## Configure how Unity blends light with GameObjects

To configure how Unity blends 2D light with the colors of 2D GameObjects, set the **Blend Style** property of the 2D light.

**Note**: Each different blend style you use creates a new light render texture, which can reduce performance. The best practice is to use only one or two different blend styles in a scene.

![A multi-colored Unity logo, with versions where Blend Style is set to Multiply and Additive.](../../../uploads/urp/2D/image_40.png)


A multi-colored Unity logo, with versions where Blend Style is set to Multiply and Additive.

## Blend overlapping lights

By default, when lights overlap, Unity blends them together by adding the colors together.

To change the amount of blending, set **Overlap Operation** to **Alpha Blend** and use the alpha value of the **Color** property to set the blend amount.

If you set the alpha value to 0, Unity doesn’t blend the lights, so one completely overlaps the other. To control which light appears in front, use the **Light Order** property.

![Overlapping red and blue lights with Overlap Operation set to Additive. The lights blend to magenta where they overlap.](../../../uploads/urp/2D/image_9.png)


Overlapping red and blue lights with Overlap Operation set to Additive. The lights blend to magenta where they overlap.


![The same lights with Overlap Operation set to Alpha Blend and the alpha value set to 0. The red light masks the areas of the blue light it overlaps.](../../../uploads/urp/2D/image_10.png)


The same lights with Overlap Operation set to Alpha Blend and the alpha value set to 0. The red light masks the areas of the blue light it overlaps.

## Additional resources

- [Light 2D component reference for URP](2DLightProperties.md)
