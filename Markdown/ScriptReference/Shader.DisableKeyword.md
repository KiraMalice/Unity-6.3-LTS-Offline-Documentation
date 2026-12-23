---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.DisableKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.DisableKeyword.html"
source_sha256: f1fec7eed5f0f2b8ad1b95d66b06f7e6596d14430494f122b91e662cb772177f
---

# [Shader](Shader.md).DisableKeyword

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void DisableKeyword(ref Rendering.GlobalKeyword keyword);
```

## Declaration

```csharp
public static void DisableKeyword(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [GlobalKeyword](Rendering.GlobalKeyword.md) to disable. |
| keyword | The name of the [GlobalKeyword](Rendering.GlobalKeyword.md) to disable. |

### Description

Disables a global shader keyword.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass a string and a [GlobalKeyword](Rendering.GlobalKeyword.md) with the given name does not exist, this function has no effect.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [GlobalKeyword](Rendering.GlobalKeyword.md). If you call this function more than once, it is best practice to create a [GlobalKeyword](Rendering.GlobalKeyword.md) struct, cache it, and use that.  
  
The following example creates a `GlobalKeyword` struct with the name `EXAMPLE_FEATURE_ON`, and caches it. It provides functions to enable and disable it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class GlobalKeywordExample : MonoBehaviour
{
    private GlobalKeyword exampleFeatureKeyword;

    private void Start()
    {
        var exampleFeatureKeyword = GlobalKeyword.Create("EXAMPLE_FEATURE_ON");
    }

    public void EnableExampleFeature()
    {
        Shader.EnableKeyword(exampleFeatureKeyword);
    }

    public void DisableExampleFeature()
    {
        Shader.DisableKeyword(exampleFeatureKeyword);
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Shader.EnableKeyword.md), [SetKeyword](Shader.SetKeyword.md), [IsKeywordEnabled](Shader.IsKeywordEnabled.md), [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md), [globalKeywords](Shader-globalKeywords.md).
