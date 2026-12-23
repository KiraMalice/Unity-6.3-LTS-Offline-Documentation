---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LocalKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LocalKeyword.html"
source_sha256: 439022ec3b307b84f1a93f343b9863bf34809c577069c888506cb7ed5415a8f4
---

# LocalKeyword

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a shader keyword declared in a shader source file.

Shader keywords determine which shader variants Unity uses. You can use a `LocalKeyword` to enable, disable, or check the state of a **local** shader keyword. For information on working with local shader keywords and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
When you declare a shader keyword in the source file for a [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md), Unity represents the keyword with a `LocalKeyword` and stores it in a [LocalKeywordSpace](Rendering.LocalKeywordSpace.md).  
  
For a [Shader](Shader.md):

- To set the state of a local shader keyword, use [Material.SetKeyword](Material.SetKeyword.md), [Material.EnableKeyword](Material.EnableKeyword.md), or [Material.DisableKeyword](Material.DisableKeyword.md).
- To check the state of a local shader keyword, use [Material.IsKeywordEnabled](Material.IsKeywordEnabled.md) or [Material.enabledKeywords](Material-enabledKeywords.md).
- To access the `LocalKeywordSpace`, use [Material.shader](Material-shader.md) to access the [Shader](Shader.md) that the material uses, and then use [Shader.keywordSpace](Shader-keywordSpace.md).

For a [ComputeShader](ComputeShader.md):

- To set the state of a local shader keyword, use [ComputeShader.SetKeyword](ComputeShader.SetKeyword.md), [ComputeShader.EnableKeyword](ComputeShader.EnableKeyword.md), or [ComputeShader.DisableKeyword](ComputeShader.DisableKeyword.md).
- To check the state of a local shader keyword, use [ComputeShader.IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md) or [ComputeShader.enabledKeywords](ComputeShader-enabledKeywords.md).
- To access the `LocalKeywordSpace`, use [ComputeShader.keywordSpace](ComputeShader-keywordSpace.md).

For a [RayTracingShader](Rendering.RayTracingShader.md):

- To set the state of a local shader keyword, use [RayTracingShader.SetKeyword](Rendering.RayTracingShader.SetKeyword.md), [RayTracingShader.EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md), or [RayTracingShader.DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md).
- To check the state of a local shader keyword, use [RayTracingShader.IsKeywordEnabled](Rendering.RayTracingShader.IsKeywordEnabled.md) or [RayTracingShader.enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md).
- To access the `LocalKeywordSpace`, use [RayTracingShader.keywordSpace](Rendering.RayTracingShader-keywordSpace.md).

In addition to this, you can also enable or disable a local or global keyword with a `CommandBuffer`. To do this, use [CommandBuffer.SetKeyword](Rendering.CommandBuffer.SetKeyword.md), [CommandBuffer.EnableKeyword](Rendering.CommandBuffer.EnableKeyword.md), or [CommandBuffer.DisableKeyword](Rendering.CommandBuffer.DisableKeyword.md).  
  
**Note:** A `LocalKeyword` is specific to a single [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instance. You cannot use it with other [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instances, even if they declare keywords with the same `name`.  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [GlobalKeyword](Rendering.GlobalKeyword.md).

### Properties

| Property | Description |
| --- | --- |
| [isDynamic](Rendering.LocalKeyword-isDynamic.md) | Specifies whether this local shader keyword is used for dynamic branching (Read Only). |
| [isOverridable](Rendering.LocalKeyword-isOverridable.md) | Whether this local shader keyword can be overridden by a global shader keyword. (Read Only). |
| [isValid](Rendering.LocalKeyword-isValid.md) | Specifies whether this local shader keyword is valid (Read Only). |
| [name](Rendering.LocalKeyword-name.md) | The name of the shader keyword (Read Only). |
| [type](Rendering.LocalKeyword-type.md) | The type of the shader keyword (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [LocalKeyword](Rendering.LocalKeyword-ctor.md) | Initializes and returns a LocalKeyword struct that represents an existing local shader keyword for a given Shader. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Rendering.LocalKeyword-operator_ne.md) | Returns true if the shader keywords are not the same. Otherwise, returns false. |
| [operator ==](Rendering.LocalKeyword-operator_eq.md) | Returns true if the shader keywords are the same. Otherwise, returns false. |
