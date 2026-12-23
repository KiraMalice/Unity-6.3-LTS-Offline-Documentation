---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetCustomEditorForRenderPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetCustomEditorForRenderPipeline.html"
source_sha256: 64df907a61a2557299a682dc88e83b71ca4e8a4a13609e38f2a165fd8544d89f
---

# [ShaderUtil](ShaderUtil.md).GetCustomEditorForRenderPipeline

## Declaration

```csharp
public static string GetCustomEditorForRenderPipeline(Shader shader,
Type renderPipelineType);
```

## Declaration

```csharp
public static string GetCustomEditorForRenderPipeline(Shader shader,
string renderPipelineType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPipelineType | The render pipeline asset type. |
| shader | The shader to check against. |

### Returns

**string**
Returns the full class name of the custom editor.

### Description

Gets the shader's custom editor class name for a specific render pipeline asset type.
