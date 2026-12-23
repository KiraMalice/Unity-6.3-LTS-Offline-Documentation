---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GlobalKeyword.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GlobalKeyword.Create.html"
source_sha256: 18222286bd909a80549a0b4678851230bdc57c8202f014abbcc7e4c7230d4f67
---

# [GlobalKeyword](Rendering.GlobalKeyword.md).Create

## Declaration

```csharp
public static Rendering.GlobalKeyword Create(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the global shader keyword. |

### Returns

**GlobalKeyword**
Returns a new instance of the GlobalKeyword class.

### Description

Creates and returns a [GlobalKeyword](Rendering.GlobalKeyword.md) that represents a new or existing global shader keyword.

Unity creates and returns a `GlobalKeyword` struct to represent the global shader keyword with the given name. If a global shader keyword with the given name does not yet exist in Unity's internal list of global shader keywords, Unity adds a global shader keyword with the given name to the list.  
  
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

Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Shader.EnableKeyword.md), [DisableKeyword](Shader.DisableKeyword.md), [SetKeyword](Shader.SetKeyword.md), [IsKeywordEnabled](Shader.IsKeywordEnabled.md), [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md), [globalKeywords](Shader-globalKeywords.md).
