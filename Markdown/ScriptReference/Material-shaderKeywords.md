---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-shaderKeywords.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-shaderKeywords.html"
source_sha256: 86b3df6e06c453a15f92a9458a72aa7c2854167694368c6d1ba3c43148b51b9a
---

# [Material](Material.md).shaderKeywords

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public string[] shaderKeywords;
```

### Description

An array containing names of the local shader keywords that are currently enabled for this material.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
**Note:** It is more efficient to use [enabledKeywords](Material-enabledKeywords.md), which returns an array of [LocalKeyword](Rendering.LocalKeyword.md) structs.  
  
This example prints the names of all currently enabled local shader keywords for a material.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public Material material;

    private void Start()
    {
        foreach (var localKeywordName in material.shaderKeywords)
        {
            Debug.Log("Local shader keyword " + localKeywordName + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Material.EnableKeyword.md), [DisableKeyword](Material.DisableKeyword.md), [SetKeyword](Material.SetKeyword.md), [Shader.keywordSpace](Shader-keywordSpace.md), [IsKeywordEnabled](Material.IsKeywordEnabled.md), [enabledKeywords](Material-enabledKeywords.md).
