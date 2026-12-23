---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetKeyword.html"
source_sha256: f13da1a513436503aefd6585831f161513fcf7ecc247ea9203fced87005f2e93
---

# [Shader](Shader.md).SetKeyword

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetKeyword(ref Rendering.GlobalKeyword keyword,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [GlobalKeyword](Rendering.GlobalKeyword.md) to enable or disable. |
| value | The desired keyword state. |

### Description

Sets the state of a global shader keyword.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
When `value` is `true`, this function calls [EnableKeyword](Shader.EnableKeyword.md). Otherwise, it calls [DisableKeyword](Shader.DisableKeyword.md).  
  
The following example creates and caches a `GlobalKeyword`, and provides a function to toggle its state.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class GlobalKeywordExample : MonoBehaviour
{
    private GlobalKeyword exampleFeatureKeyword;

    private void Start()
    {
        // Create and cache the GlobalKeyword
        exampleFeatureKeyword = GlobalKeyword.Create("EXAMPLE_FEATURE_ON");
    }

    public void ToggleExampleFeature()
    {
        // Get the current state of the global keyword
        bool state = Shader.IsKeywordEnabled(exampleFeatureKeyword);

        // Toggle the state
        Shader.SetKeyword(exampleFeatureKeyword, !state);
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Shader.EnableKeyword.md), [DisableKeyword](Shader.DisableKeyword.md), [IsKeywordEnabled](Shader.IsKeywordEnabled.md), [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md), [globalKeywords](Shader-globalKeywords.md).
