---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.PlatformKeywordSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.PlatformKeywordSet.html"
source_sha256: 889f71ca703c37d41c875815b3fb0b00a02e4b152de8d692e6bad6bb05d02553
---

# PlatformKeywordSet

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A collection of [ShaderKeyword](Rendering.ShaderKeyword.md) that represents a specific platform variant.

A `PlatformKeywordKeywordSet` represents a part of one [shader variant](../Manual/shader-variants.md), a unique combination of keywords you can use to enable or disable functionality within a shader.  
  
`PlatformKeywordSet` mirrors [ShaderKeywordSet](Rendering.ShaderKeywordSet.md)'s functionality, but does not contain user-defined keywords.
Instead, this struct provides information on the rendering capabilities and rendering API of the target platform.
For example, [framebuffer fetch](../Manual/SL-PlatformDifferences.md) (represented via the keyword [BuiltinShaderDefine.UNITY\_FRAMEBUFFER\_FETCH\_AVAILABLE](Rendering.BuiltinShaderDefine.UNITY_FRAMEBUFFER_FETCH_AVAILABLE.md)) may be available when compiling a shader for [BuildTarget.Android](BuildTarget.Android.md), but not for [BuildTarget.StandaloneWindows](BuildTarget.StandaloneWindows.md).  
  
For more information on shader variants and keywords, refer to [Shader variants and keywords](../Manual/shader-variants-and-keywords.md) and [Changing how shaders work via branching and keywords](../Manual/SL-MultipleProgramVariants.md).  
  
Additional resources: [ShaderKeyword](Rendering.ShaderKeyword.md), [Shader.EnableKeyword](Shader.EnableKeyword.md), [Shader.EnableKeyword](Shader.EnableKeyword.md).

### Public Methods

| Method | Description |
| --- | --- |
| [Disable](Rendering.PlatformKeywordSet.Disable.md) | Disable a specific shader keyword. |
| [Enable](Rendering.PlatformKeywordSet.Enable.md) | Enable a specific shader keyword. |
| [IsEnabled](Rendering.PlatformKeywordSet.IsEnabled.md) | Check whether a specific shader keyword is enabled. |
