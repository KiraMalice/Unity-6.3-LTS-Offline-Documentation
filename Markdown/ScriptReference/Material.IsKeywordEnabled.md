---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.IsKeywordEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.IsKeywordEnabled.html"
source_sha256: 6938478cff1f85189457db1c9c991ba553fa4e8d5b7e1bede97789e64f86434e
---

# [Material](Material.md).IsKeywordEnabled

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public bool IsKeywordEnabled(ref Rendering.LocalKeyword keyword);
```

## Declaration

```csharp
public bool IsKeywordEnabled(string keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The [LocalKeyword](Rendering.LocalKeyword.md) to check. |
| keyword | The name of the [LocalKeyword](Rendering.LocalKeyword.md) to check. |

### Returns

**bool**
Returns `true` if a [LocalKeyword](Rendering.LocalKeyword.md) with the given name is enabled for this material.

### Description

Checks whether a local shader keyword is enabled for this material.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass in a [LocalKeyword](Rendering.LocalKeyword.md) and it does not exist in the [Shader.keywordSpace](Shader-keywordSpace.md) for the shader that this material uses, this function returns `false`. If you pass a string and a [LocalKeyword](Rendering.LocalKeyword.md) with that `name` does not exist in the [Shader.keywordSpace](Shader-keywordSpace.md) for the shader that this material uses, this function returns `false`.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [LocalKeyword](Rendering.LocalKeyword.md). If you call this function more than once, it's best practice to create a [LocalKeyword](Rendering.LocalKeyword.md) struct, cache it, and use that.  
  
**Note:** A `LocalKeyword` is specific to a single [Shader](Shader.md) or [ComputeShader](ComputeShader.md) instance. You cannot use it with other [Shader](Shader.md) or [ComputeShader](ComputeShader.md) instances, even if they declare keywords with the same name.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

// This example iterates over the local shader keywords in the local
// keyword space for a graphics shader. It determines whether each
// keyword is overridden by a global shader keyword and prints its
// state.
public class KeywordExample : MonoBehaviour
{
    public Material material;

    void Start()
    {
        CheckShaderKeywordState();
    }

    void CheckShaderKeywordState()
    {
        // Get the instance of the Shader class that the material uses
        Shader shader = material.shader;

        // Get all the local keywords that affect the Shader
        LocalKeywordSpace keywordSpace = shader.keywordSpace;

        // Iterate over the local keywords
        foreach (LocalKeyword localKeyword in keywordSpace.keywords)
        {
            // If the local keyword is overridable,
            // and a global keyword with the same name exists and is enabled,
            // then Unity uses the global keyword state
            if (localKeyword.isOverridable && Shader.IsKeywordEnabled(localKeyword.name))
            {
                Debug.Log("Local keyword with name of " + localKeyword.name + " is overridden by a global keyword, and is enabled");
            }
            // Otherwise, Unity uses the local keyword state
            else
            {
                string state = material.IsKeywordEnabled(localKeyword) ? "enabled" : "disabled";
                Debug.Log("Local keyword with name of " + localKeyword.name + " is " + state);
            }
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Material.EnableKeyword.md), [DisableKeyword](Material.DisableKeyword.md), [SetKeyword](Material.SetKeyword.md), [Shader.keywordSpace](Shader-keywordSpace.md), [enabledKeywords](Material-enabledKeywords.md), [shaderKeywords](Material-shaderKeywords.md).
