---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader-keywordSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader-keywordSpace.html"
source_sha256: e3728c7073affeea7a07d3d1ecb55af966326eca3bf7772ba14618436be4a244
---

# [RayTracingShader](Rendering.RayTracingShader.md).keywordSpace

## Declaration

```csharp
public Rendering.LocalKeywordSpace keywordSpace;
```

### Description

The local keyword space of this ray tracing shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
`keywordSpace` represents all keywords declared in the source file for a ray tracing shader. For information about declaring and using shader keywords in shader source files, see [Shader keywords](../Manual/shader-keywords.md).  
  
This example iterates over the local shader keywords in the local keyword space for a ray tracing shader. It determines whether they are overridden by a global shader keyword, and prints their state.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public RayTracingShader rayTracingShader;

    void Start()
    {
        CheckShaderKeywordState();
    }

    void CheckShaderKeywordState()
    {
        // Get all the local keywords that affect the ray tracing shader
        var keywordSpace = rayTracingShader.keywordSpace;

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
                var state = rayTracingShader.IsKeywordEnabled(localKeyword) ? "enabled" : "disabled";
                Debug.Log("Local keyword with name of " + localKeyword.name + " is " + state);
            }
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md), [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md), [SetKeyword](Rendering.RayTracingShader.SetKeyword.md), [IsKeywordEnabled](Rendering.RayTracingShader.IsKeywordEnabled.md), [enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md), [shaderKeywords](Rendering.RayTracingShader-shaderKeywords.md).
