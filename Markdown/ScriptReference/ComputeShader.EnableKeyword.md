---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.EnableKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.EnableKeyword.html"
source_sha256: 28d9c43ca71c2dc4c6b4822e94bc4c78c13fa06f382176aefda9ca8b58e78c6e
---

# [ComputeShader](ComputeShader.md).EnableKeyword

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void EnableKeyword(ref Rendering.LocalKeyword keyword);
```

## Declaration

```csharp
public void EnableKeyword(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [LocalKeyword](Rendering.LocalKeyword.md) to enable. |
| keyword | The name of the [LocalKeyword](Rendering.LocalKeyword.md) to enable. |

### Description

Enables a local shader keyword for this compute shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass in a [LocalKeyword](Rendering.LocalKeyword.md) and it does not exist in the [keywordSpace](ComputeShader-keywordSpace.md), this function has no effect. If you pass a string and a [LocalKeyword](Rendering.LocalKeyword.md) with that `name` does not exist in the [keywordSpace](ComputeShader-keywordSpace.md), this function has no effect.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [LocalKeyword](Rendering.LocalKeyword.md). If you call this function more than once, it is best practice to create a [LocalKeyword](Rendering.LocalKeyword.md) struct, cache it, and use that.  
  
**Note:** A `LocalKeyword` is specific to a single [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instance. You cannot use it with other [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instances, even if they declare keywords with the same name.  
  
The following example creates a `LocalKeyword` struct with the name `EXAMPLE_FEATURE_ON`, and caches it. It provides functions to enable and disable it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ComputeKeywordExample : MonoBehaviour
{
    public ComputeShader computeShader;
    private LocalKeyword exampleFeatureKeyword;

    void Start()
    {
        // Create and cache the LocalKeyword
        exampleFeatureKeyword = new LocalKeyword(computeShader, "EXAMPLE_FEATURE_ON");
    }

    public void EnableExampleFeature()
    {
        computeShader.EnableKeyword(exampleFeatureKeyword);
    }

    public void DisableExampleFeature()
    {
        computeShader.DisableKeyword(exampleFeatureKeyword);
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [DisableKeyword](ComputeShader.DisableKeyword.md), [SetKeyword](ComputeShader.SetKeyword.md), [keywordSpace](ComputeShader-keywordSpace.md), [IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md), [enabledKeywords](ComputeShader-enabledKeywords.md), [shaderKeywords](ComputeShader-shaderKeywords.md).
