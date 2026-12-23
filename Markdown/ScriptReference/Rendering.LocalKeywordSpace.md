---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LocalKeywordSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LocalKeywordSpace.html"
source_sha256: 93c9d2696edb2b0da0db66a7af0cbf5b771d207b029f71802944fbd12bf58c4e
---

# LocalKeywordSpace

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents the local keyword space of a [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md).

Shader keywords determine which shader variants Unity uses. For information on working with local shader keywords and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
When you declare a [shader keyword](../Manual/shader-keywords.md) in the source file for a [Shader](Shader.md), [ComputeShader](ComputeShader.md) or [RayTracingShader](Rendering.RayTracingShader.md), Unity represents the keyword with a [LocalKeyword](Rendering.LocalKeyword.md) and stores it in a `LocalKeywordSpace`.  
  
What keywords a space contains depends on the type of shader:

- For a [Shader](Shader.md), see [Shader.keywordSpace](Shader-keywordSpace.md).
- For a [ComputeShader](ComputeShader.md), see [ComputeShader.keywordSpace](ComputeShader-keywordSpace.md).
- For a [RayTracingShader](Rendering.RayTracingShader.md), see [RayTracingShader.keywordSpace](Rendering.RayTracingShader-keywordSpace.md).

Additional resources: [Introduction to shader variants](../Manual/shader-variants.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [ComputeShader.keywordSpace](ComputeShader-keywordSpace.md), [RayTracingShader.keywordSpace](Rendering.RayTracingShader-keywordSpace.md), [Shader.keywordSpace](Shader-keywordSpace.md).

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

### Properties

| Property | Description |
| --- | --- |
| [keywordCount](Rendering.LocalKeywordSpace-keywordCount.md) | The number of local shader keywords in this local keyword space. (Read Only) |
| [keywordNames](Rendering.LocalKeywordSpace-keywordNames.md) | An array containing the names of all local shader keywords in this local keyword space. (Read Only) |
| [keywords](Rendering.LocalKeywordSpace-keywords.md) | An array containing all LocalKeyword structs in this local keyword space. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [FindKeyword](Rendering.LocalKeywordSpace.FindKeyword.md) | Searches for a local shader keyword with a given name in the keyword space. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Rendering.LocalKeywordSpace-operator_ne.md) | Returns true if the local shader keyword spaces are not the same. Otherwise, returns false. |
| [operator ==](Rendering.LocalKeywordSpace-operator_eq.md) | Returns true if the local shader keyword spaces are the same. Otherwise, returns false. |
