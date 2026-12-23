---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/tilemaps/tilemaps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/tilemaps/tilemaps.html"
source_sha256: 866c602d3940e5aaa09fa25588a39821275eb50a029d53f375b6e7060dd4ed6d
---

# Introduction to tilemaps

![An example of a 2D farming game that uses rectangular tilemap. The environment is laid out on a rectangular grid.](../../../uploads/Main/tilemap_example_rectangular.jpg)


An example of a 2D farming game that uses rectangular tilemap. The environment is laid out on a rectangular grid.

Build the game world and levels of your 2D project by painting tiles onto the scene.

**Note:** To use tilemaps, make sure the 2D Tilemap Editor package is installed in your project. For more information, refer to [set up your project for 2D games](../setup-project-2d-game.md).

To paint with tiles, follow these steps:

1. [Create a tile palette](tiles-for-tilemaps/create-tile-assets.md), which is a collection of tile assets you paint with. Tile assets are rectangular, isometric, or hexagonal sprites.
2. Create a tilemap, which is the area you paint the tiles onto, then paint your tiles. For more information, refer to [Paint tiles into the scene](work-with-tilemaps/create-tilemap.md).

## Render Pipeline Compatibility

Tilemaps are supported by all render pipelines that support 2D projects.

## Types of tilemap

Unity supports the tilemaps with the following tile layouts:

- Rectangular. This is the default.
- Hexagonal. This type of tilemap is often used for strategy games. You can align the hexagons so they have a point at the top, or a flat edge at the top.
- Isometric. This type of tilemap uses a 2D grid to create the illusion of 3D height and depth.

![A rectangular tilemap, a flat top hexagonal tilemap, a point top hexagonal tilemap, and an isometric tilemap](../../../uploads/Main/tilemap_shapes.png)


A rectangular tilemap, a flat top hexagonal tilemap, a point top hexagonal tilemap, and an isometric tilemap

## Additional resources

- [Tilemap API documentation](../../ScriptReference/Tilemaps.Tilemap.md)
- [2D Tilemap Extras](https://docs.unity3d.com/Packages/com.unity.2d.tilemap.extras@latest)
