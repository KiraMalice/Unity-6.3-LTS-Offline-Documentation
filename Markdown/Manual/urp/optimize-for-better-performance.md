---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/optimize-for-better-performance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/optimize-for-better-performance.html"
source_sha256: af3b3087473645524fb9bcb7f6f5d7fbd3fa57a0db6622dfa95770df5c3cd5a0
---

# Adjust settings to improve performance in URP

If the performance of your Universal Render Pipeline (URP) project seems slow, you can adjust settings to increase performance.

Based on your [analysis](analyze-your-project.md), you can adjust the following settings in the [Universal Render Pipeline (URP) Asset](universalrp-asset.md) or the [Universal Renderer asset](urp-universal-renderer.md) to improve the performance of your project.

Depending on your project or the platforms you target, some settings might not have a significant effect. There might also be other settings that have an effect on performance in your project.

| **Setting** | **Where the setting is** | **What to do for better performance** |
| --- | --- | --- |
| **Accurate G-buffer normals** | [Universal Renderer](urp-universal-renderer.md) > **Rendering** | Disable if you use the Deferred rendering path |
| **Additional Lights** > **Cast Shadows** | [URP asset](universalrp-asset.md) > **Lighting** | Disable |
| **Additional Lights** > **Cookie Atlas Format** | URP asset > **Lighting** | Set to **Color Low** |
| **Additional Lights** > **Cookie Atlas Resolution** | URP asset > **Lighting** | Set to the lowest you can accept |
| **Additional Lights** > **Per Object Limit** | URP asset > **Lighting** | Set to the lowest you can accept. This setting has no effect if you use the Deferred or Forward+ rendering paths. |
| **Additional Lights** > **Shadow Atlas Resolution** | URP asset > **Lighting** | Set to the lowest you can accept |
| **Additional Lights** > **Shadow Resolution** | URP asset > **Lighting** | Set to the lowest you can accept |
| **Cascade Count** | URP asset > **Shadows** | Set to the lowest you can accept |
| **Conservative Enclosing Sphere** | URP asset > **Shadows** | Enable |
| **Technique** | [Decal Renderer Feature](renderer-feature-decal.md) | Set to **Screen Space**, and set **Normal Blend** to **Low** or **Medium** |
| **Fast sRGB/Linear conversion** | URP asset > **Post Processing** | Enable |
| **Grading Mode** | URP asset > **Post Processing** | Set to **Low Dynamic Range** |
| **LOD Cross Fade Dither** | URP asset > **Quality** | Set to **Bayer Matrix** |
| **LUT size** | URP asset > **Post Processing** | Set to the lowest you can accept |
| **Main Light** > **Cast Shadows** | URP asset > **Lighting** | Disable |
| **Max Distance** | URP asset > **Shadows** | Reduce |
| **Opaque Downsampling** | URP asset > **Rendering** | If **Opaque Texture** is enabled in the URP asset, set to **4x Bilinear** |
| **Render Scale** | URP asset > **Quality** | Set to below 1.0 |
| **Soft Shadows** | URP asset > **Shadows** | Disable, or set to **Low** |
| **Upscaling Filter** | URP asset > **Quality** | Set to **Bilinear** or **Nearest-Neighbor** |

Refer to the following for more information on the settings:

- [Deferred Rendering Path in URP](rendering/deferred-rendering-path-landing.md)
- [Forward rendering paths in URP](rendering/forward-rendering-paths.md)
- [Decal Renderer Feature](renderer-feature-decal.md)
- [Universal Render Pipeline asset](universalrp-asset.md)
- [Universal Renderer](urp-universal-renderer.md)

## Additional resources

- [Understand performance in URP](understand-performance.md)
- [Configure for better performance](configure-for-better-performance.md)
- [Graphics performance and profiling](https://docs.unity3d.com/Manual/graphics-performance-profiling.html)
- [Best practices for profiling game performance](https://unity.com/how-to/best-practices-for-profiling-game-performance)
- [Tools for profiling and debugging](https://unity.com/how-to/profiling-and-debugging-tools)
- [Graphics rendering: Getting the best performance with Unity 6](https://www.youtube.com/watch?v=Oc6T4hh5gaI)
- [Performance tips and tricks from a Unity consultant](https://www.youtube.com/watch?v=CmD8MVGkDxQ)
