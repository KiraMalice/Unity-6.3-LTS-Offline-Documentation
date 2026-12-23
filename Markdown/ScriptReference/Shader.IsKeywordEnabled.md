---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.IsKeywordEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.IsKeywordEnabled.html"
source_sha256: 94d9416512d98f05493c2e7fa4c05b547dd284fdfed97d1552c40b05e7553e97
---

# [Shader](Shader.md).IsKeywordEnabled

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static bool IsKeywordEnabled(ref Rendering.GlobalKeyword keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [GlobalKeyword](Rendering.GlobalKeyword.md) to check. |

### Returns

**bool**
Returns true if the given global shader keyword is enabled. Otherwise, returns false.

### Description

Checks whether a global shader keyword is enabled.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass a string and a [GlobalKeyword](Rendering.GlobalKeyword.md) with that `name` does not exist in the [keywordSpace](Shader-keywordSpace.md), this function returns `false`.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [GlobalKeyword](Rendering.GlobalKeyword.md). If you call this function more than once, it is best practice to create a [GlobalKeyword](Rendering.GlobalKeyword.md) struct, cache it, and use that.  
  
This example checks whether a global shader keyword with the name `EXAMPLE_FEATURE_ON` is enabled.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class GlobalKeywordExample : MonoBehaviour
{
    private GlobalKeyword exampleFeatureKeyword;

    private void Start()
    {
        exampleFeatureKeyword = GlobalKeyword.Create("EXAMPLE_FEATURE_ON");

        if (Shader.IsKeywordEnabled(exampleFeatureKeyword))
        {
            Debug.Log("Global shader keyword " + exampleFeatureKeyword.name + " is currently enabled");
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Shader.EnableKeyword.md), [DisableKeyword](Shader.DisableKeyword.md), [SetKeyword](Shader.SetKeyword.md), [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md), [globalKeywords](Shader-globalKeywords.md).

---

## Declaration

```csharp
public static bool IsKeywordEnabled(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The name of the [GlobalKeyword](Rendering.GlobalKeyword.md) to check. |

### Returns

**bool**
Returns true if a global shader keyword with the given name exists, and is enabled. Otherwise, returns false.

### Description

Checks whether a global shader keyword is enabled.

If a global shader keyword with the given name does not exist, this function returns false. Otherwise, this version of `IsKeywordEnabled` behaves the same as the version that has a [GlobalKeyword](Rendering.GlobalKeyword.md) as its parameter.
