---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader-shaderKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader-shaderKeywords.html"
source_sha256: 752e1ee5652d87b51293967e7a21ada53ca1ff44b0e9f06b297d53ca363190ed
---

# [RayTracingShader](Rendering.RayTracingShader.md).shaderKeywords

## Declaration

```csharp
public string[] shaderKeywords;
```

### Description

An array containing names of the local shader keywords that are currently enabled for this ray tracing shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
**Note:** It is more efficient to use [enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md), which returns an array of [LocalKeyword](Rendering.LocalKeyword.md) structs.  
  
This example prints the names of all currently enabled local shader keywords for a ray tracing shader.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public RayTracingShader rayTracingShader;

    private void Start()
    {
        foreach (var localKeywordName in rayTracingShader.shaderKeywords)
        {
            Debug.Log("Local shader keyword " + localKeywordName + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md), [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md), [SetKeyword](Rendering.RayTracingShader.SetKeyword.md), [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), [IsKeywordEnabled](Rendering.RayTracingShader.IsKeywordEnabled.md), [enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md).
