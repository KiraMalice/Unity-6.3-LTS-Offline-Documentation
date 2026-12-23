---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.IsKeywordEnabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.IsKeywordEnabled.html"
source_sha256: d11fba04ab0c568c251c2dc0ac316a42846cf0f19b88ebf0e38c920034ceb941
---

# [RayTracingShader](Rendering.RayTracingShader.md).IsKeywordEnabled

## Declaration

```csharp
public bool IsKeywordEnabled(string keyword);
```

## Declaration

```csharp
public bool IsKeywordEnabled(ref Rendering.LocalKeyword keyword);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keyword | The local keyword to check. |

### Returns

**bool**
Returns true if the given [LocalKeyword](Rendering.LocalKeyword.md) is enabled for this ray tracing shader. Otherwise, returns false.

### Description

Checks whether a local shader keyword is enabled for this ray tracing shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
If you pass in a [LocalKeyword](Rendering.LocalKeyword.md) and it does not exist in the [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), this function returns `false`. If you pass a string and a [LocalKeyword](Rendering.LocalKeyword.md) with that `name` does not exist in the [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), this function returns `false`.  
  
The version of this function that takes a string as a parameter is slower than the version that takes a [LocalKeyword](Rendering.LocalKeyword.md). If you call this function more than once, it is best practice to create a [LocalKeyword](Rendering.LocalKeyword.md) struct, cache it, and use that.  
  
**Note:** A `LocalKeyword` is specific to a single [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instance. You cannot use it with other [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md) instances, even if they declare keywords with the same name.  
  
This example iterates over the local shader keywords in the local keyword space for a ray tracing shader. It determines whether they are overridden by a global shader keyword, and prints their state.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class Example : MonoBehaviour
{
    public RayTracingShader rayTracingShader;

    void Start()
    {
        CheckShaderKeywordState();
    }

    void CheckShaderKeywordState()
    {
        // Get all the local keywords that affect the RayTracingShader
        var keywordSpace = rayTracingShader.keywordSpace;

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
                var state = rayTracingShader.IsKeywordEnabled(localKeyword) ? "enabled" : "disabled";
                Debug.Log("Local keyword with name of " + localKeyword.name + " is " + state);
            }
        }
    }
}
```

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Rendering.RayTracingShader.EnableKeyword.md), [DisableKeyword](Rendering.RayTracingShader.DisableKeyword.md), [SetKeyword](Rendering.RayTracingShader.SetKeyword.md), [keywordSpace](Rendering.RayTracingShader-keywordSpace.md), [enabledKeywords](Rendering.RayTracingShader-enabledKeywords.md), [shaderKeywords](Rendering.RayTracingShader-shaderKeywords.md).
