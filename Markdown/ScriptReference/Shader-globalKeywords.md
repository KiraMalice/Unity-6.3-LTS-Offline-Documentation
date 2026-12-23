---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader-globalKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader-globalKeywords.html"
source_sha256: 27967cd6defae4322c5c8c2a4f93071672c858500b7521a94cd90114fe2fb9fb
---

# [Shader](Shader.md).globalKeywords

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static GlobalKeyword[] globalKeywords;
```

### Description

An array containing the global shader keywords that currently exist. This includes enabled and disabled global shader keywords.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
This example prints the name and state of all currently registered global shader keywords.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    private void Start()
    {
        foreach (var globalKeyword in Shader.globalKeywords)
        {
            var state = Shader.IsKeywordEnabled(globalKeyword) ? "enabled" : "disabled";
            Debug.Log("A global shader shader keyword with the name " + globalKeyword.name + " exists, and is currently " + state);
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Shader.EnableKeyword.md), [DisableKeyword](Shader.DisableKeyword.md), [SetKeyword](Shader.SetKeyword.md), [IsKeywordEnabled](Shader.IsKeywordEnabled.md), [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md).
