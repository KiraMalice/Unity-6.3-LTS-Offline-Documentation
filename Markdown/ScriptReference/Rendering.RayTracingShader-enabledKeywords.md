---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader-enabledKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader-enabledKeywords.html"
source_sha256: bc8389b76b958ba256b8036ccfa281163db596842065ba36a5e2aaa18be190a5
---

# [RayTracingShader](Rendering.RayTracingShader.md).enabledKeywords

## Declaration

```csharp
public LocalKeyword[] enabledKeywords;
```

### Description

An array containing the local shader keywords that are currently enabled for this ray tracing shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
This example prints the names of all currently enabled local shader keywords for a ray tracing shader.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public RayTracingShader rayTracingShader;

    private void Start()
    {
        foreach (var localKeyword in rayTracingShader.enabledKeywords)
        {
            Debug.Log("Local shader keyword " + localKeyword.name + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md), [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md), [SetKeyword](Rendering.RayTracingShader.SetKeyword.md), [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), [IsKeywordEnabled](Rendering.RayTracingShader.IsKeywordEnabled.md), [shaderKeywords](Rendering.RayTracingShader-shaderKeywords.md).
