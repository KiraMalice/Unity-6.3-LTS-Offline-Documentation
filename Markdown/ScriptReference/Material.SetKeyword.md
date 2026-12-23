---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetKeyword.html"
source_sha256: 6ddfaf592e13ab2f4245e694e8eb6d221aeb0910e8b0d3fd6ed68f5a0e325bf6
---

# [Material](Material.md).SetKeyword

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetKeyword(ref Rendering.LocalKeyword keyword,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [LocalKeyword](Rendering.LocalKeyword.md) to enable or disable. |
| value | The desired keyword state. |

### Description

Sets the state of a local shader keyword for this material.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
When `value` is `true`, this function calls [EnableKeyword](Material.EnableKeyword.md). Otherwise, it calls [DisableKeyword](Material.DisableKeyword.md).  
  
If the [LocalKeyword](Rendering.LocalKeyword.md) does not exist in the [Shader.keywordSpace](Shader-keywordSpace.md) for the shader that this material uses, this function has no effect.  
  
The following example creates and caches a `LocalKeyword`, and provides a function to toggle its state.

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

    public void ToggleExampleFeature()
    {
        // Get the current state of the local keyword
        bool state = material.IsKeywordEnabled(exampleFeatureKeyword);

        // Toggle the state
        material.SetKeyword(exampleFeatureKeyword, !state);
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Material.EnableKeyword.md), [DisableKeyword](Material.DisableKeyword.md), [Shader.keywordSpace](Shader-keywordSpace.md), [IsKeywordEnabled](Material.IsKeywordEnabled.md), [enabledKeywords](Material-enabledKeywords.md), [shaderKeywords](Material-shaderKeywords.md).
