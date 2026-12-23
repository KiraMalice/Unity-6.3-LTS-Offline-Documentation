---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-Texture2DArray-import.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-Texture2DArray-import.html"
source_sha256: 558f520afd3905fb26edc3d5e4709177b8b2eed453da371a73cc8b184bbe1a6b
---

# Create a 2D texture array

To create a 2D texture array, import a flipbook texture. A flipbook texture contains multiple textures arranged in a grid.

Follow these steps:

1. Import the texture into your project.
2. In the **Project** window, select the texture. Unity displays the texture import settings in the **Inspector** window.

   ![An example flipbook texture.](../../uploads/Main/TextureImporter-Flipbook-2D.jpg)


   An example flipbook texture.
3. In the **Inspector** window, set **Texture Shape** to **2D Array**.
4. Set **Columns** and **Rows** to the appropriate values for your flipbook texture.
5. Select **Apply**.

Unity adds a texture array slice for each cell in the flipbook texture.

For more information, refer to [Import a texture](ImportingTextures.md).
