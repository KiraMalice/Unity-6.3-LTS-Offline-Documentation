---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.EnableKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.EnableKeyword.html"
source_sha256: dfb20f9b576d456db074b6e829b44d0e82499619e37f39faf7d2538752c9245f
---

# [RayTracingShader](Rendering.RayTracingShader.md).EnableKeyword

## Declaration

```csharp
public void EnableKeyword(string keyword);
```

## Declaration

```csharp
public void EnableKeyword(ref Rendering.LocalKeyword keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The local keyword to enable. |

### Description

Enables a local shader keyword for this ray tracing shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass in a [LocalKeyword](Rendering.LocalKeyword.md) and it does not exist in the [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), this function has no effect. If you pass a string and a [LocalKeyword](Rendering.LocalKeyword.md) with that `name` does not exist in the [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), this function has no effect.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [LocalKeyword](Rendering.LocalKeyword.md). If you call this function more than once, it is best practice to create a [LocalKeyword](Rendering.LocalKeyword.md) struct, cache it, and use that.  
  
**Note:** A `LocalKeyword` is specific to a single [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instance. You cannot use it with other [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instances, even if they declare keywords with the same name.  
  
The following example creates a `LocalKeyword` struct with the name `EXAMPLE_FEATURE_ON`, and caches it. It provides functions to enable and disable it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class RayTracingShaderKeywordExample : MonoBehaviour
{
    public RayTracingShader rayTracingShader;
    private LocalKeyword exampleFeatureKeyword;

    void Start()
    {
        // Create and cache the LocalKeyword
        exampleFeatureKeyword = new LocalKeyword(rayTracingShader, "EXAMPLE_FEATURE_ON");
    }

    public void EnableExampleFeature()
    {
        rayTracingShader.EnableKeyword(exampleFeatureKeyword);
    }

    public void DisableExampleFeature()
    {
        rayTracingShader.DisableKeyword(exampleFeatureKeyword);
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md), [SetKeyword](Rendering.RayTracingShader.SetKeyword.md), [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), [IsKeywordEnabled](Rendering.RayTracingShader.IsKeywordEnabled.md), [enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md), [shaderKeywords](Rendering.RayTracingShader-shaderKeywords.md).
