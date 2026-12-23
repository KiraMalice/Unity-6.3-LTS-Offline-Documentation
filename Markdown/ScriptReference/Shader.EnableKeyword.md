---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.EnableKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.EnableKeyword.html"
source_sha256: 4c48042e6c9b37e704d76044da325b3d3cc3158259a8f77e3df4067a559280ac
---

# [Shader](Shader.md).EnableKeyword

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void EnableKeyword(ref Rendering.GlobalKeyword keyword);
```

## Declaration

```csharp
public static void EnableKeyword(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [GlobalKeyword](Rendering.GlobalKeyword.md) to enable. |
| keyword | The name of the [GlobalKeyword](Rendering.GlobalKeyword.md) to enable. |

### Description

Enables a global shader keyword.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass a string and a [GlobalKeyword](Rendering.GlobalKeyword.md) with the given name does not exist, this function automatically creates it.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [GlobalKeyword](Rendering.GlobalKeyword.md). If you call this function more than once, it is best practice to create a [GlobalKeyword](Rendering.GlobalKeyword.md) struct, cache it, and use that.  
  
The keyword is case-sensitive.  
  
The following example creates a `GlobalKeyword` struct with the name `EXAMPLE_FEATURE_ON`, and caches it. It provides functions to enable and disable it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class GlobalKeywordExample : MonoBehaviour
{
    private GlobalKeyword exampleFeatureKeyword;

    private void Start()
    {
        exampleFeatureKeyword = GlobalKeyword.Create("EXAMPLE_FEATURE_ON");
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

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [DisableKeyword](Shader.DisableKeyword.md), [SetKeyword](Shader.SetKeyword.md), [IsKeywordEnabled](Shader.IsKeywordEnabled.md), [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md), [globalKeywords](Shader-globalKeywords.md).
