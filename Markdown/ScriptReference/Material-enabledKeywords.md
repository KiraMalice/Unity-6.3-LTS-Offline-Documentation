---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-enabledKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-enabledKeywords.html"
source_sha256: 2bb6b7497e619f56f706b30fa4cfdcdfe0137825d5f46112c8de8a558936751e
---

# [Material](Material.md).enabledKeywords

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public LocalKeyword[] enabledKeywords;
```

### Description

An array containing the local shader keywords that are currently enabled for this material.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
This example prints the names of all currently enabled local shader keywords for a material.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public Material material;

    private void Start()
    {
        foreach (var localKeyword in material.enabledKeywords)
        {
            Debug.Log("Local shader keyword " + localKeyword.name + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Material.EnableKeyword.md), [DisableKeyword](Material.DisableKeyword.md), [SetKeyword](Material.SetKeyword.md), [Shader.keywordSpace](Shader-keywordSpace.md), [IsKeywordEnabled](Material.IsKeywordEnabled.md), [shaderKeywords](Material-shaderKeywords.md).
