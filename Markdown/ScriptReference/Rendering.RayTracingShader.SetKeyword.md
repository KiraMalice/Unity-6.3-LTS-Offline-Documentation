---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetKeyword.html"
source_sha256: b9da78d2a53d7775d60a09a0368f3425714434a49e4d4a07197f71ea93ffcbf3
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetKeyword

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

Sets the state of a local shader keyword for this ray tracing shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
When `value` is `true`, this function calls [EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md). Otherwise, it calls [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md).  
  
If the [LocalKeyword](Rendering.LocalKeyword.md) does not exist in the [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), this function has no effect.  
  
The following example toggles the state of all local shader keywords in a ray tracing shader.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public RayTracingShader rayTracingShader;

    void Start()
    {
        // Get all the local keywords that affect the RayTracingShader
        var keywordSpace = rayTracingShader.keywordSpace;

        // Iterate over the local keywords
        foreach (var localKeyword in keywordSpace.keywords)
        {
            // Get the current state of the local keyword
            bool state = rayTracingShader.IsKeywordEnabled(localKeyword);

            // Toggle the state
            rayTracingShader.SetKeyword(localKeyword, !state);
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md), [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md), [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), [IsKeywordEnabled](Rendering.RayTracingShader.IsKeywordEnabled.md), [enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md), [shaderKeywords](Rendering.RayTracingShader-shaderKeywords.md).
