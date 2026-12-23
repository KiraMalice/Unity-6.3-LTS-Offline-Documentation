---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-AlphaToMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-AlphaToMask.html"
source_sha256: 9c14b52a2a7a61f94de5e4548ea3bfee7bf8e2882ef97108e0954ba07fc2e02e
---

# AlphaToMask command in ShaderLab reference

Enables or disables [alpha-to-coverage](https://en.wikipedia.org/wiki/Alpha_to_coverage) mode on the GPU.

## Render pipeline compatibility

| **Feature name** | **Universal Render Pipeline (URP)** | **High Definition Render Pipeline (HDRP)** | **Custom SRP** | **Built-in Render Pipeline** |
| --- | --- | --- | --- | --- |
| **AlphaToMask** | Yes | Yes | Yes | Yes |

## Syntax

This command makes a change to the render state. Use it in a `Pass` block to set the render state for that Pass, or use it in a `SubShader` block to set the render state for all Passes in that SubShader.

| **Signature** | **Example syntax** | **Function** |
| --- | --- | --- |
| `AlphaToMask <state>` | `AlphaToMask Off` | Enables or disables alpha-to-coverage mode. |

## Parameters

| **Parameter** | **Value** | **Function** |
| --- | --- | --- |
| **state** | `On` | Enables alpha-to-coverage mode. |
|  | `Off` | Disables alpha-to-coverage mode. |

## Additional resources

- [Reduce aliasing with AlphaToMask mode](writing-shader-alpha-to-mask.md)
