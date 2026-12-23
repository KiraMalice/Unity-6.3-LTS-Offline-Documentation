---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader-globalRenderPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader-globalRenderPipeline.html"
source_sha256: b7fe99c49ffb375aa1f9f28809b3b796e0179d6a4aed6ac219c5f2e6a2854038
---

# [Shader](Shader.md).globalRenderPipeline

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static string globalRenderPipeline;
```

### Description

Render pipeline currently in use.

This value is used to filter sub shaders based on the "RenderPipeline" tag. If a sub shader uses the "RenderPipeline" tag, it is used if and only if globalRenderPipeline matches the value completely. A sub shader that doesn't use the "RenderPipeline" tag will match all render pipelines. A matching sub shader is selected for all shaders when this value changes.
