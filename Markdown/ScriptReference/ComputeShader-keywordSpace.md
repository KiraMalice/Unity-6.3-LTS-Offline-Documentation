---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader-keywordSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader-keywordSpace.html"
source_sha256: 6eb557165ba801e00370a26a0a6cf18425018436527afc90af4112ea6186b0da
---

# [ComputeShader](ComputeShader.md).keywordSpace

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

## Declaration

```csharp
public Rendering.LocalKeywordSpace keywordSpace;
```

### Description

The local keyword space of this compute shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
`keywordSpace` represents all keywords declared in the source file for a compute shader. For information about declaring and using shader keywords in shader source files, see [Shader keywords](../Manual/shader-keywords.md).  
  
This example iterates over the local shader keywords in the local keyword space for a compute shader. It determines whether they are overridden by a global shader keyword, and prints their state.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public ComputeShader computeShader;

    void Start()
    {
        CheckShaderKeywordState();
    }

    void CheckShaderKeywordState()
    {
        // Get all the local keywords that affect the Compute Shader
        var keywordSpace = computeShader.keywordSpace;

        // Iterate over the local keywords
        foreach (var localKeyword in keywordSpace.keywords)
        {
            // If the local keyword is overridable,
            // and a global keyword with the same name exists and is enabled,
            // then Unity uses the global keyword state
            if (localKeyword.isOverridable && Shader.IsKeywordEnabled(localKeyword.name))
            {
                Debug.Log("Local keyword with name of " + localKeyword.name + " is overridden by a global keyword, and is enabled");
            }
            // Otherwise, Unity uses the local keyword state
            else
            {
                var state = computeShader.IsKeywordEnabled(localKeyword) ? "enabled" : "disabled";
                Debug.Log("Local keyword with name of " + localKeyword.name + " is " + state);
            }
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](ComputeShader.EnableKeyword.md), [DisableKeyword](ComputeShader.DisableKeyword.md), [SetKeyword](ComputeShader.SetKeyword.md), [IsKeywordEnabled](ComputeShader.IsKeywordEnabled.md), [enabledKeywords](ComputeShader-enabledKeywords.md), [shaderKeywords](ComputeShader-shaderKeywords.md).
