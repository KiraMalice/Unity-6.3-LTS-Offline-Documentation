---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/visual-effects-lines-trails-billboards.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/visual-effects-lines-trails-billboards.html"
source_sha256: 4c88b0abc210f416d0ba8378f10442fa26fc3f75f696e3b93fdef6a44558afa5
---

# Lines and trails

Unity uses specialized components to configure and render lines, trails, and billboards.

| **Topic** | **Description** |
| --- | --- |
| [Rendering lines](rendering-lines.md) | Techniques for rendering individual lines in 3D space, and applying materials to those lines. |
| [Rendering trails](rendering-trails.md) | Techniques for rendering trails that appear behind moving GameObjects, and applying materials to those trails. |

## Render pipeline information

How you work with lines and trails depends on the render pipeline you use.

| **Feature name** | **Universal Render Pipeline (URP)** | **High Definition Render Pipeline (HDRP)** | **Built-in Render Pipeline** |
| --- | --- | --- | --- |
| **Line Renderer component** | Yes. | Yes. | Yes. |
| **Trail Renderer component** | Yes.  You can also use VFX Graph to create a custom trail effect. | Yes.  You can also use VFX Graph to create a custom trail effect. | Yes. |

## Additional resources

- [2D images for low level of detail (LOD)](2d-images-lod.md)
