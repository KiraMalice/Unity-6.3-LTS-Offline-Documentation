---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderCompilerPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderCompilerPlatform.html"
source_sha256: 841a0bbaf45eb890e3ccfe44322f39cf253f8fc63d91369bc0925aa47614921c
---

# ShaderCompilerPlatform

enumeration

## Declaration

```csharp

```

### Description

Shader compiler used to generate player data shader variants.

In Unity, [shader programs](../Manual/SL-ShaderPrograms.md) are written in a variant of [HLSL](../Manual/SL-ShadingLanguage.md) language.  
  
 Each [platform](../Manual/PlatformSpecific.md) supports one or multiple graphics APIs. For example, Vulkan and Direct3D 12 are both supported in Windows.
When building a standalone player, for each supported graphics API, Unity runs a corresponding shader compiler which generates the shader variants and cross-compiles the shader snippet into the shading language natively supported by the graphics API.  
  
 Additional resources: [IPreprocessShaders.OnProcessShader](Build.IPreprocessShaders.OnProcessShader.md), [Shader language](../Manual/SL-ShadingLanguage.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.ShaderCompilerPlatform.None.md) | Provide a reasonable value for non initialized variables. |
| [D3D](Rendering.ShaderCompilerPlatform.D3D.md) | Compiler used with Direct3D 11 and Direct3D 12 graphics API on Windows platforms. |
| [GLES3x](Rendering.ShaderCompilerPlatform.GLES3x.md) | Compiler used with OpenGL ES 3.x and WebGL 2.0 graphics APIs on Android, iOS, Windows and WebGL platforms. |
| [XboxOneD3D11](Rendering.ShaderCompilerPlatform.XboxOneD3D11.md) | Compiler used with Direct3D 11 graphics API on XBox One. |
| [Metal](Rendering.ShaderCompilerPlatform.Metal.md) | Compiler used with Metal graphics API on macOS, iOS and tvOS platforms. |
| [OpenGLCore](Rendering.ShaderCompilerPlatform.OpenGLCore.md) | Compiler used with OpenGL core graphics API on macOS, Linux and Windows platforms. |
| [Vulkan](Rendering.ShaderCompilerPlatform.Vulkan.md) | Compiler used with Vulkan graphics API on Android, Linux and Windows platforms. |
| [XboxOneD3D12](Rendering.ShaderCompilerPlatform.XboxOneD3D12.md) | Compiler used with Direct3D 12 graphics API on XBox One. |
| [WebGPU](Rendering.ShaderCompilerPlatform.WebGPU.md) | Compiler used with WebGPU graphics API. |
