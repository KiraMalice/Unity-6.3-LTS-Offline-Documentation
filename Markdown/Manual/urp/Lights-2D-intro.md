---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/Lights-2D-intro.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/Lights-2D-intro.html"
source_sha256: 053a6db753b4ed9b66999c7690b11b8b6e0bcec41a4d2335c1c15ff1b67fcd48
---

# Introduction to 2D lighting in URP

Add 2D lights to scenes to light 2D GameObjects such as sprites, tilemaps, and sprite shapes in the Universal Render Pipeline (URP).

**Note**: 2D lighting is not physically-based, unlike [3D lighting](../LightingOverview.md).

## Types of 2D light

There are four types of 2D light:

- 2D spot light: Emits light from a point in a specific direction with a cone-shaped area of effect.
- 2D sprite light: Emits light in the shape of a sprite.
- 2D freeform light: Emits light as a custom polygon shape that you can edit.
- 2D global light: Lights all 2D GameObjects equally with no attenuation. You can only use one global light per blend style and sorting layer.

![Left: A 2D spot light in the Editor window. Right: The resulting light effect. The sprite is lit from one direction.](../../../uploads/urp/2D/point-light-in-edit-mode-and-effect.png)


Left: A 2D spot light in the Editor window. Right: The resulting light effect. The sprite is lit from one direction.


![Left: A 2D sprite light in the Editor window. Right: The resulting light effect. The sprite is lit in the shape of the selected sprite.](../../../uploads/urp/2D/selected-sprite-resulting-effect.png)


Left: A 2D sprite light in the Editor window. Right: The resulting light effect. The sprite is lit in the shape of the selected sprite.


![Left: A 2D freeform light in the Editor window. Right: The resulting light effect. The object is lit by the polygon shape of the Freeform Light.](../../../uploads/urp/2D/free-form-light-in-edit-and-resulting.png)


Left: A 2D freeform light in the Editor window. Right: The resulting light effect. The object is lit by the polygon shape of the Freeform Light.

## How Unity renders 2D lights

Unity renders 2D lights and shadows in three stages:

1. Draws the shapes of 2D shadows into one or more shadow textures.
2. Draws the color and shape of each 2D light into one or more light textures.
3. Renders the lit GameObjects onto the screen, using the information from the textures.

By default, Unity tries to render all the light and shadow textures before it renders any GameObjects into the scene. This approach improves performance, because Unity avoids alternating between rendering to the textures and rendering to the screen.

For more information, refer to [Optimize 2D lights with batching](2d-light-batching-debugger.md).

## Additional resources

- [Light 2D component reference for URP](2DLightProperties.md)
- [Configure a 2D light](2d-light-properties-explained.md)
