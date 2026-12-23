---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.DisableKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.DisableKeyword.html"
source_sha256: c694265778144de15faee450ac4548ddd2af4ecb17989be9f573856b54f0472e
---

# [Material](Material.md).DisableKeyword

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void DisableKeyword(ref Rendering.LocalKeyword keyword);
```

## Declaration

```csharp
public void DisableKeyword(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [LocalKeyword](Rendering.LocalKeyword.md) to disable. |
| keyword | The name of the [LocalKeyword](Rendering.LocalKeyword.md) to disable. |

### Description

Disables a local shader keyword for this material.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass in a [LocalKeyword](Rendering.LocalKeyword.md) and it does not exist in the [Shader.keywordSpace](Shader-keywordSpace.md) for the shader that this material uses, this function has no effect. If you pass a string and a [LocalKeyword](Rendering.LocalKeyword.md) with that `name` does not exist in the [Shader.keywordSpace](Shader-keywordSpace.md) for the shader that this material uses, this function has no effect.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [LocalKeyword](Rendering.LocalKeyword.md). If you call this function more than once, it is best practice to create a [LocalKeyword](Rendering.LocalKeyword.md) struct, cache it, and use that.  
  
**Note:** A `LocalKeyword` is specific to a single [Shader](Shader.md) or [ComputeShader](ComputeShader.md) instance. You cannot use it with other [Shader](Shader.md) or [ComputeShader](ComputeShader.md) instances, even if they declare keywords with the same name.  
  
The following example creates a `LocalKeyword` struct with the name `EXAMPLE_FEATURE_ON`, and caches it. It provides functions to enable and disable it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class MaterialKeywordExample : MonoBehaviour
{
    public Material material;
    private LocalKeyword exampleFeatureKeyword;

    void Start()
    {
        // Get the instance of the Shader class that this material uses
        var shader = material.shader;

        // Create and cache the LocalKeyword
        exampleFeatureKeyword = new LocalKeyword(shader, "EXAMPLE_FEATURE_ON");
    }

    public void EnableExampleFeature()
    {
        material.EnableKeyword(exampleFeatureKeyword);
    }

    public void DisableExampleFeature()
    {
        material.DisableKeyword(exampleFeatureKeyword);
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Material.EnableKeyword.md), [SetKeyword](Material.SetKeyword.md), [Shader.keywordSpace](Shader-keywordSpace.md), [IsKeywordEnabled](Material.IsKeywordEnabled.md), [enabledKeywords](Material-enabledKeywords.md), [shaderKeywords](Material-shaderKeywords.md).
