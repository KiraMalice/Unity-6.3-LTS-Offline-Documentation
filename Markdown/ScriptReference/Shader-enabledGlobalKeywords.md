---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader-enabledGlobalKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader-enabledGlobalKeywords.html"
source_sha256: ae268bc86cea3df71c12181576462057ee2a2c900e2e82a606464647318e2fbc
---

# [Shader](Shader.md).enabledGlobalKeywords

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static GlobalKeyword[] enabledGlobalKeywords;
```

### Description

An array containing the global shader keywords that are currently enabled.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
This example prints the names of all currently enabled global shader keywords.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    private void Start()
    {
        foreach (var globalKeyword in Shader.enabledGlobalKeywords)
        {
            Debug.Log("Global shader keyword " + globalKeyword.name + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Shader.EnableKeyword.md), [DisableKeyword](Shader.DisableKeyword.md), [SetKeyword](Shader.SetKeyword.md), [IsKeywordEnabled](Shader.IsKeywordEnabled.md), [globalKeywords](Shader-globalKeywords.md).
