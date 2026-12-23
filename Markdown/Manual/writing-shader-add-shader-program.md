---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/writing-shader-add-shader-program.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/writing-shader-add-shader-program.html"
source_sha256: 3d947d7800d0ec62d54ab20bc339bccaae34f9f92f9d69718605487e620949da
---

# Add an HLSL shader program

To add a High-Level Shader Language (HLSL) program to a [shader file](class-Shader.md), add the code to the `Pass` block. Wrap the code in `HLSLPROGRAM` and `ENDHLSL` macros. For example:

```
Shader "Examples/ExampleShader"
{
    SubShader
    {
        Pass
        {                
              Name "ExamplePassName"

              HLSLPROGRAM

                // Add HLSL shader program code here
                
              ENDHLSL
        }
    }
}
```

## Additional resources

- [ShaderLab: adding shader programs](shader-shaderlab-code-blocks.md)
