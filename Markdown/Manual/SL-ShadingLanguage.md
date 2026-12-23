---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/SL-ShadingLanguage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/SL-ShadingLanguage.html"
source_sha256: 71108d0d5a41df3058b7fee9780b78dcaafde5ab666774cdbbc546ff7a15f63f
---

# Introduction to writing shaders in code

How you write custom shaders in Unity depends on the render pipeline you use:

- For guidance and examples for the Universal Render Pipeline (URP), see [URP: Writing custom shaders](urp/writing-custom-shaders-urp.md).
- For guidance and examples for the Built-in Render Pipeline, see [Example shaders for the Built-in Render Pipeline](built-in-shader-examples.md).
- It is not recommended to write your own shader programs for HDRP, due to the complexity of the code. Instead, use [Shader Graph](shader-graph.md) to create Shader objects without writing code.
- For an example of a simple vertex and fragment shader for a custom Scriptable Render Pipeline, see [Creating a simple render loop in a custom render pipeline](https://docs.unity3d.com/Packages/com.unity.render-pipelines.core@17.0/manual/index.html).

## Languages

When you write shaders for Unity, you use the following languages:

- A programming language called HLSL. Use this to write the shader programs themselves. For more information on HLSL, see [HLSL in Unity](writing-shader-writing-shader-programs-hlsl.md).
- A Unity-specific language called ShaderLab. Use this to define a [Shader object](shader-objects.md), which acts as a container for your shader programs. For more information on ShaderLab, see [ShaderLab](SL-Reference.md).

You do not need to use different languages for different platforms; Unity compiles your HLSL and ShaderLab code into different languages for different graphics APIs. For more information, see [Shader compilation](shader-compilation.md).

**Note:** You can also directly write your shader programs in GLSL and Metal if you want. This is not recommended or needed as part of a normal workflow. For more information on using GLSL, see [GLSL in Unity](SL-GLSLShaderPrograms.md).

### ShaderLab

ShaderLab is a declarative language that you use in shader source files. It uses a nested-braces syntax to describe a Shader object.

There are many things that you can define in ShaderLab, but the most common are:

- Defining the overall structure of the Shader object. See [ShaderLab: creating a Shader](SL-Shader.md), [ShaderLab: creating a SubShader](SL-SubShader.md), and [ShaderLab: creating a Pass](SL-Pass.md).
- Using code blocks to add shader programs written in HLSL. See [ShaderLab: adding shader programs](shader-shaderlab-code-blocks.md).
- Using commands to set the render state of the GPU before it executes a shader program, or to perform an operation involving another Pass. See [ShaderLab: commands](SL-Reference.md).
- Exposing properties from your shader code so you can edit them in the material Inspector and save as part of a material asset. See [ShaderLab: defining material properties](SL-Properties.md).
- Specifying package requirements for SubShaders and Passes. This enables Unity to run certain SubShaders and Passes only when particular packages are installed in the Unity project. See [ShaderLab: specifying package requirements](SL-PackageRequirements.md).
- Defining fallback behavior for when Unity cannot run any of the SubShaders with a Shader object on the current hardware. See [ShaderLab: assigning a fallback](SL-Fallback.md).

In the Built-In Render Pipeline, you can also write Surface Shaders. They are a simplified way of writing shaders that interact with lighting. For more information, see [Surface Shaders](SL-SurfaceShaders.md).

## Writing shaders for different graphics APIs

In some cases, you must write your shader code differently depending on the graphics API that you are targeting. For information on this, see [Writing shaders for different graphics APIs](SL-PlatformDifferences.md).
