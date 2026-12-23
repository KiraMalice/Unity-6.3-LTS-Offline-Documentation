---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderData.Pass.CompileVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderData.Pass.CompileVariant.html"
source_sha256: 4e44f8c49b45a8c59bbd2c65984bc00a724e6c3c6ca16de184a19a2708478ef6
---

# [ShaderData.Pass](ShaderData.Pass.md).CompileVariant

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget);
```

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
bool forExternalTool);
```

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
Rendering.GraphicsTier tier);
```

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
Rendering.GraphicsTier tier,
bool forExternalTool);
```

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
BuiltinShaderDefine[] platformKeywords);
```

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
BuiltinShaderDefine[] platformKeywords,
bool forExternalTool);
```

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
BuiltinShaderDefine[] platformKeywords,
Rendering.GraphicsTier tier);
```

## Declaration

```csharp
public ShaderData.VariantCompileInfo CompileVariant(Rendering.ShaderType shaderType,
string[] keywords,
Rendering.ShaderCompilerPlatform shaderCompilerPlatform,
BuildTarget buildTarget,
BuiltinShaderDefine[] platformKeywords,
Rendering.GraphicsTier tier,
bool forExternalTool);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shaderType | The shader type within this pass to compile. (e.g. Vertex, Fragment, etc.) Some platforms (OpenGLCore, GLES3x, Switch and Vulkan) include all stages within the Vertex shader type. |
| keywords | The keywords to use during the compilation. |
| shaderCompilerPlatform | The shader compiler platform to compile for. |
| buildTarget | The build target to compile for. |
| forExternalTool | Indicates whether to prepare the bytecode for Unity or to use with external tools. |
| tier | An optional graphics tier. |
| platformKeywords | An optional set of platform keywords. If you do not provide any, Unity uses the default keywords for the given platform, target, and tier. |

### Returns

**VariantCompileInfo**
The compiled variant result, including resource layout information and bytecode. If the pass doesn't include the requested program, or if the pass is not the correct type, this function still succeeds but returns empty bytecode.

### Description

Compiles a shader variant for this shader pass and returns its bytecode and resource layout.
