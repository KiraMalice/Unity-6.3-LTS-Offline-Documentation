---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetShaderPlatformKeywordsForBuildTarget.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetShaderPlatformKeywordsForBuildTarget.html"
source_sha256: 3b9c0ea919d38b670b7d01ca950de21a17ce19dd4855ec60ef463fed65dd4e4f
---

# [ShaderUtil](ShaderUtil.md).GetShaderPlatformKeywordsForBuildTarget

## Declaration

```csharp
public static BuiltinShaderDefine[] GetShaderPlatformKeywordsForBuildTarget(Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
Rendering.GraphicsTier tier);
```

## Declaration

```csharp
public static BuiltinShaderDefine[] GetShaderPlatformKeywordsForBuildTarget(Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shaderCompilerPlatform | The shader compiler platform. |
| buildTarget | The build target. |
| tier | An optional graphics tier. |

### Returns

**BuiltinShaderDefine[]**
Returns an array of built-in shader defines needed to compile a shader for the given target.

### Description

Gets the platform keywords for a shader, given a shader compiler platform, build target, and optional graphics tier. These platform keywords are necessary to properly compile a shader for a given target.
