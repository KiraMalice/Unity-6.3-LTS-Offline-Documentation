---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.SetKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.SetKeyword.html"
source_sha256: d5af6d7d18e53525eacc4d4d25e5f104550897310bd95249fc23c1a22ffd62f5
---

# [ComputeShader](ComputeShader.md).SetKeyword

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public void SetKeyword(ref Rendering.LocalKeyword keyword,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [LocalKeyword](Rendering.LocalKeyword.md) keyword to enable or disable. |
| value | The desired keyword state. |

### Description

Sets the state of a local shader keyword for this compute shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
When `value` is `true`, this function calls [EnableKeyword](ComputeShader.EnableKeyword.md). Otherwise, it calls [DisableKeyword](ComputeShader.DisableKeyword.md).  
  
If the [LocalKeyword](Rendering.LocalKeyword.md) does not exist in the [keywordSpace](ComputeShader-keywordSpace.md), this function has no effect.  
  
The following example toggles the state of all local shader keywords in a compute shader.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public ComputeShader computeShader;

    void Start()
    {
        // Get all the local keywords that affect the Compute Shader
        var keywordSpace = computeShader.keywordSpace;

        // Iterate over the local keywords
        foreach (var localKeyword in keywordSpace.keywords)
        {
            // Get the current state of the local keyword
            bool state = computeShader.IsKeywordEnabled(localKeyword);

            // Toggle the state
            computeShader.SetKeyword(localKeyword, !state);
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](ComputeShader.EnableKeyword.md), [DisableKeyword](ComputeShader.DisableKeyword.md), [keywordSpace](ComputeShader-keywordSpace.md), [IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md), [enabledKeywords](ComputeShader-enabledKeywords.md), [shaderKeywords](ComputeShader-shaderKeywords.md).
