---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-Texture3D-preview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-Texture3D-preview.html"
source_sha256: d616838281aca35ee0fec1ba7ef8c4cab6c2da5162f5e5a7c689ed7b279766f4
---

# Preview a 3D texture

To preview a 3D texture, do one of the following:

- Use the Inspector window.
- Draw the 3D texture in the Scene view.

## Use the Inspector window

To preview a 3D texture, select the texture in the **Project** window. In the **Inspector** window, Unity displays the preview of the texture at the bottom of the **Texture Import Settings** window.

There are three different 3D texture preview modes available:

- **Volume** mode displays the 3D texture as a translucent cube. Click and drag the cube to rotate the preview.
- **Slice** mode displays a 2D slice of each of the three axes of the 3D texture. Use the **X**, **Y** and **Z** sliders to select the slices to preview.
- **SDF** mode displays the 3D texture as a signed distance field (SDF) in 3D space.

Refer to [3D texture preview reference](class-Texture3D-reference.md) for more information.

## Draw the 3D texture in the Scene view

Use the [`Handles`](../ScriptReference/Handles.md) API to draw the 3D texture in the Scene view. The `Handles` API lets you use custom gradients and configure how you draw the texture.

Refer to the following for more information:

- [`Handles.DrawTexture3DVolume`](../ScriptReference/Handles.DrawTexture3DVolume.md)
- [`Handles.DrawTexture3DSlice`](../ScriptReference/Handles.DrawTexture3DSlice.md)
- [`Handles.DrawTexture3DSDF`](../ScriptReference/Handles.DrawTexture3DSDF.md)
