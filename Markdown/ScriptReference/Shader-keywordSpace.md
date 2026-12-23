---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader-keywordSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader-keywordSpace.html"
source_sha256: db2423bea087f96088e6ff20b1557c03810281ccb8a04674ae310931d20eeca1
---

# [Shader](Shader.md).keywordSpace

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public Rendering.LocalKeywordSpace keywordSpace;
```

### Description

The local keyword space of this shader.

Shader keywords determine which shader variants Unity uses. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and [global shader keywords](Rendering.GlobalKeyword.md) and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
`keywordSpace` contains:

- All keywords [declared in the source file](../Manual/SL-MultipleProgramVariants-declare.md).
- All keywords declared in dependencies of that source file. This means all Shaders that are included via the [Fallback command](../Manual/SL-Fallback.md), and all Passes that are included via the [UsePass command](../Manual/SL-UsePass.md).
- All [built-in keywords](../Manual/shader-keywords-built-in.md).

This property only describes the space of all local keywords for this shader. To change the state of any keyword, see [Material.EnableKeyword](Material.EnableKeyword.md) and [Material.DisableKeyword](Material.DisableKeyword.md).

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
