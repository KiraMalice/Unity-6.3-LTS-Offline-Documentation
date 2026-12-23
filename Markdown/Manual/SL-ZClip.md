---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-ZClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-ZClip.html"
source_sha256: f5092b34d8388983859d8d323cd7a074d0ea8af849affd21e55c4ca8f03a3d3e
---

# ZClip command in ShaderLab reference

Sets the GPU’s depth clip mode, which determines how the GPU handles fragments that are outside of the near and far planes.

## Render pipeline compatibility

| **Feature name** | **Universal Render Pipeline (URP)** | **High Definition Render Pipeline (HDRP)** | **Custom SRP** | **Built-in Render Pipeline** |
| --- | --- | --- | --- | --- |
| **ZClip** | Yes | Yes | Yes | Yes |

## Syntax

This command makes a change to the render state. Use it in a `Pass` block to set the render state for that Pass, or use it in a `SubShader` block to set the render state for all Passes in that SubShader.

| **Signature** | **Example syntax** | **Function** |
| --- | --- | --- |
| ZClip [enabled] | ZClip True | Sets the depth clip mode. |

## Parameters

| **Parameter** | **Value** | **Function** |
| --- | --- | --- |
| enabled | True | Sets the depth clip mode to clip.  This is the default setting. |
|  | False | Sets the depth clip mode to clamp.  Fragments closer than the near plane are at the near plane exactly, and fragments further away than the far plane are at the far plane exactly. |

## Additional resources

- [Set the depth bias in a shader](writing-shader-set-depth-bias.md)
- [Set the depth clip mode in a shader](writing-shader-set-zclip.md)
- [Set the depth testing mode in a shader](writing-shader-set-ztest.md)
