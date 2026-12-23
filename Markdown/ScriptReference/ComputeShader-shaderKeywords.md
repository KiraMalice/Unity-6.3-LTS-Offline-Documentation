---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader-shaderKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader-shaderKeywords.html"
source_sha256: 8aac591aa9f6d66c7c2a9ce4704f5eacd5555cacca36190ac55a73928da7128c
---

# [ComputeShader](ComputeShader.md).shaderKeywords

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public string[] shaderKeywords;
```

### Description

An array containing names of the local shader keywords that are currently enabled for this compute shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
**Note:** It is more efficient to use [enabledKeywords](ComputeShader-enabledKeywords.md), which returns an array of [LocalKeyword](Rendering.LocalKeyword.md) structs.  
  
This example prints the names of all currently enabled local shader keywords for a compute shader.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public ComputeShader computeShader;

    private void Start()
    {
        foreach (var localKeywordName in computeShader.shaderKeywords)
        {
            Debug.Log("Local shader keyword " + localKeywordName + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](ComputeShader.EnableKeyword.md), [DisableKeyword](ComputeShader.DisableKeyword.md), [SetKeyword](ComputeShader.SetKeyword.md), [keywordSpace](ComputeShader-keywordSpace.md), [IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md), [enabledKeywords](ComputeShader-enabledKeywords.md).
