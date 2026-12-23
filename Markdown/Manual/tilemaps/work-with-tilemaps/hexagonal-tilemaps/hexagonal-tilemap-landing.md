---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/tilemaps/work-with-tilemaps/hexagonal-tilemaps/hexagonal-tilemap-landing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/tilemaps/work-with-tilemaps/hexagonal-tilemaps/hexagonal-tilemap-landing.html"
source_sha256: d74a797fabf443439ac5178ce092f741a0ad653207560c863be67ba85d554a0a
---

# Hexagonal tilemaps

Create hexagonal tilemaps, which use a 2D grid of hexagonal tiles. Hexagonal tiles are often used in strategic tabletop games, because they have consistent distance between their centres and any point on their edge, and neighboring tiles always share edges. This makes them ideal for constructing almost any kind of large play area and allows players to make tactical decisions regarding movement and positioning.

The two types of hexagonal tilemap in Unity are point top and flat top.

A point top tilemap has the following properties:

- The hexagons are aligned so their points are at the top and bottom.
- Every other row is offset to the right by half a cell.

![Example: Hexagonal Point Top Tilemap. Offset rows are colored in yellow.](../../../../../uploads/Main/hex-tilemap-pointtop-offset.png)


Example: Hexagonal Point Top Tilemap. Offset rows are colored in yellow.

A flat top tilemap has the following properties:

- The hexagons are aligned so their flat sides are at the top and bottom.
- The x and y axes are swapped, so for example the x value of the **Cell Size** property affects vertical distance, and the y value affects horizontal distance.
- Every other column is offset down by half a cell.

![Example: Hexagonal Flat Top Tilemap. Offset columns are colored in yellow.](../../../../../uploads/Main/hex-tilemap-flattop-offset.png)


Example: Hexagonal Flat Top Tilemap. Offset columns are colored in yellow.

## Create a hexagonal tilemap

To create a hexagonal tilemap, do the following:

1. Import your sprites. For more information, refer to [Import a sprite or spritesheet texture](../../../sprite/import-images-sprites/import-images-sprites-landing.md) and [Cut out sprites from a texture](../../../sprite/sprite-editor/use-editor.md).

   **Note:** If you have a spritesheet with hexagon sprites, you can still slice them into rectangles as usual in the Sprite Editor.
2. To create a tile palette with a hexagonal grid, [create a tile palette](../../tiles-for-tilemaps/create-tile-assets.md) and set its type to either **Hexagonal Point Top** or **Hexagonal Flat Top**.
3. To create a hexagonal tilemap to paint on, [create a tilemap in the scene](../create-tilemap.md#create-tilemap-in-scene) and set its **Cell Layout** to **Hexagon**.

If you import individual sprites, you can also set the **Sprite Mode** of the imported texture to **Polygon**, then use the **Sprite Polygon Mode Editor** to cut out the hexagon. For more information, refer to [Sprite Editor tab reference](../../../sprite/sprite-editor/sprite-editor-window-reference.md).

## Additional resources

- [Introduction to tilemaps](../../tilemaps.md)
- [Isometric tilemaps](../isometric-tilemaps/isometric-tilemap-landing.md)
