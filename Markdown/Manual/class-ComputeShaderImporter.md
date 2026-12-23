---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/class-ComputeShaderImporter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/class-ComputeShaderImporter.html"
source_sha256: ad7485c61084d7dc0148ae3ead96a54ce562ba7198af0632253af9ca5e3ebbf6
---

# Compute shader Import Settings window reference

[Switch to Scripting](../ScriptReference/ComputeShaderImporter.md "Go to ComputeShaderImporter page in the Scripting Reference")

View the properties and compiled code of a [compute shader](class-ComputeShader.md).

## Imported object

| **Property** | **Description** |
| --- | --- |
| **Kernels** | Displays the names of the kernels the shader code defines, and which graphics APIs Unity compiles the kernels for. |
| **Preprocess only** | Sets **Show compiled code** to generate only the preprocessed code instead of the final code. For more information, refer to [Shader compilation](shader-compilation.md). |
| **Strip #line directives** | Removes `#line` statements that display how the preprocessed code maps to the original HLSL code. This property is available only if you enable **Preprocess only**. |
| **Show compiled code** | Opens your text editor with the shader code Unity compiles. |

## Additional resources

- [Create a compute shader](class-ComputeShader-create.md)
- [Shader Import Settings window reference](class-ShaderImporter.md)
