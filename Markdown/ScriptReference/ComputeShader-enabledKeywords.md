---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader-enabledKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader-enabledKeywords.html"
source_sha256: 2de81cefc183f395e2f7c4524349ff3291b696f08c6cd843be11d852e2681eeb
---

# [ComputeShader](ComputeShader.md).enabledKeywords

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public LocalKeyword[] enabledKeywords;
```

### Description

An array containing the local shader keywords that are currently enabled for this compute shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
This example prints the names of all currently enabled local shader keywords for a compute shader.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public ComputeShader computeShader;

    private void Start()
    {
        foreach (var localKeyword in computeShader.enabledKeywords)
        {
            Debug.Log("Local shader keyword " + localKeyword.name + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](ComputeShader.EnableKeyword.md), [DisableKeyword](ComputeShader.DisableKeyword.md), [SetKeyword](ComputeShader.SetKeyword.md), [keywordSpace](ComputeShader-keywordSpace.md), [IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md), [shaderKeywords](ComputeShader-shaderKeywords.md).
