---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/sprite/9-slice/9-slicing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/sprite/9-slice/9-slicing.html"
source_sha256: 82971fd1b2648b3ef827abf6d400b5a23d18fc09be685326c35142ec46308d9e
---

# 9-slicing

9-slicing is a 2D technique that allows you to resize a sprite without creating multiple sprites for all the different sizes.

To use 9-slicing, you create a sprite with nine sections. The different sections stretch or repeat in different ways to keep the sprite in proportion.

9-slicing is useful for creating patterns, walls, or floors in a 2D environment.

**Note**: You can only use a [Box Collider 2D](../../2d-physics/collider/box-collider-2d-reference.md) or [Polygon Collider 2D](../../2d-physics/collider/polygon-collider-2d-reference.md) component to add a collision shape to a 9-sliced sprite. For more information, refer to [9-slice a sprite](set-sprite-9slicing.md).

## 9-slicing modes

If you don’t use 9-slicing, the entire sprite stretches when you change its dimensions.

![A square floor sprite.](../../../../uploads/Main/9-slice-4.jpg)


A square floor sprite.


![The same sprite resized so its wider. The floor, walls, and corners all stretch horizontally.](../../../../uploads/Main/9-slice-5.png)


The same sprite resized so it’s wider. The floor, walls, and corners all stretch horizontally.

With 9-slicing, you can resize the sprite using sliced mode or tiled mode.

### Sliced

In sliced mode, the sprite does the following:

- The corners stay the same size.
- The top and bottom borders of the sprite stretch only horizontally.
- The left and right borders of the sprite stretch only vertically.
- The center stretches horizontally and vertically.

![The same sprite in sliced mode, resized so its wider.](../../../../uploads/Main/9-slice-6.png)


The same sprite in sliced mode, resized so it’s wider.

### Tiled

In tiled mode, the sprite does the following:

- The corners stay the same size.
- The top and bottom borders of the sprite repeat horizontally.
- The left and right borders of the sprite repeat vertically.
- The center repeats horizontally and vertically.

![The same sprite in tiled mode, resized so its wider.](../../../../uploads/Main/9-slice-7.png)


The same sprite in tiled mode, resized so it’s wider.

You can control how Unity repeats the texture across the resized sprite. For more information, refer to [9-slice a sprite](set-sprite-9slicing.md).

## Additional resources

- [Import a sprite or texture](../import-images-sprites/import-images-sprites-landing.md)
- [Set background images](../../UIB-styling-ui-backgrounds.md) in the UI Toolkit documentation.
