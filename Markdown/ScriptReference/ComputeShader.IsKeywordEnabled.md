---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeShader.IsKeywordEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeShader.IsKeywordEnabled.html"
source_sha256: 9cd2bdc637619b2b044e25c07984d332436bbefe9d78d0f9af398584b546f05c
---

# [ComputeShader](ComputeShader.md).IsKeywordEnabled

[Switch to Manual](../Manual/class-ComputeShader.md "Go to ComputeShader Component in the Manual")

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
Returns true if the given [LocalKeyword](Rendering.LocalKeyword.md) is enabled for this compute shader. Otherwise, returns false.

### Description

Checks whether a local shader keyword is enabled for this compute shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass in a [LocalKeyword](Rendering.LocalKeyword.md) and it does not exist in the [keywordSpace](ComputeShader-keywordSpace.md), this function returns `false`. If you pass a string and a [LocalKeyword](Rendering.LocalKeyword.md) with that `name` does not exist in the [keywordSpace](ComputeShader-keywordSpace.md), this function returns `false`.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [LocalKeyword](Rendering.LocalKeyword.md). If you call this function more than once, it is best practice to create a [LocalKeyword](Rendering.LocalKeyword.md) struct, cache it, and use that.  
  
**Note:** A `LocalKeyword` is specific to a single [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instance. You cannot use it with other [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instances, even if they declare keywords with the same name.  
  
This example iterates over the local shader keywords in the local keyword space for a compute shader. It determines whether they are overridden by a global shader keyword, and prints their state.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public ComputeShader computeShader;

    void Start()
    {
        CheckShaderKeywordState();
    }

    void CheckShaderKeywordState()
    {
        // Get all the local keywords that affect the Compute Shader
        var keywordSpace = computeShader.keywordSpace;

        // Iterate over the local keywords
        foreach (var localKeyword in keywordSpace.keywords)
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
                var state = computeShader.IsKeywordEnabled(localKeyword) ? "enabled" : "disabled";
                Debug.Log("Local keyword with name of " + localKeyword.name + " is " + state);
            }
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](ComputeShader.EnableKeyword.md), [DisableKeyword](ComputeShader.DisableKeyword.md), [SetKeyword](ComputeShader.SetKeyword.md), [keywordSpace](ComputeShader-keywordSpace.md), [enabledKeywords](ComputeShader-enabledKeywords.md), [shaderKeywords](ComputeShader-shaderKeywords.md).
