---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderKeywordSet.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderKeywordSet.html"
source_sha256: eff9153ce7c8bbeb3f07a40106658af02ce98a79189e3dcafe9f2cf0cdbb7c0f
---

# ShaderKeywordSet

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A collection of [ShaderKeyword](Rendering.ShaderKeyword.md) that represents a specific shader variant.

A `ShaderKeywordSet` represents a single [shader variant](../Manual/shader-variants.md), a unique combination of keywords which are used to enable or disable functionality within a shader.
Note that this struct will not contain information on all keywords available to a shader -- for example, some platform-related keywords are stored in [PlatformKeywordSet](Rendering.PlatformKeywordSet.md).  
  
`ShaderKeywordSet` is designed to be accessed at build time via [IPreprocessShaders](Build.IPreprocessShaders.md) or [IPreprocessComputeShaders](Build.IPreprocessComputeShaders.md).
Do not instantiate nor use this struct in isolation.
Use these callbacks in [scriptable stripping](../Manual/shader-variant-stripping.md) to reduce build times by culling unused variants before they are compiled.
For example, if you know that two distinct keywords will never need to be enabled at the same time, you may strip any variants with both keywords enabled.  
  
For more information on shader keywords, see [Changing how shaders work via branching and keywords](../Manual/SL-MultipleProgramVariants.md).  
  
Additional resources: [ShaderKeyword](Rendering.ShaderKeyword.md), [Shader.EnableKeyword](Shader.EnableKeyword.md), [Shader.EnableKeyword](Shader.EnableKeyword.md).

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEditor.Build;
using UnityEditor.Rendering;

class ShaderDebugBuildPreprocessor : IPreprocessShaders
{
    ShaderKeyword m_KeywordToStrip;

    public ShaderDebugBuildPreprocessor()
    {
        m_KeywordToStrip = new ShaderKeyword("DEBUG");
    }

    // Use callbackOrder to set when Unity calls this shader preprocessor. Unity starts with the preprocessor that has the lowest callbackOrder value.
    public int callbackOrder { get { return 0; } }

    public void OnProcessShader(
        Shader shader, ShaderSnippetData snippet, IList<ShaderCompilerData> data)
        {

        for (int i = 0; i < data.Count; ++i)
        {
            if (data[i].shaderKeywordSet.IsEnabled(m_KeywordToStrip) && !EditorUserBuildSettings.development)
            {
                var foundKeywordSet = string.Join(" ", data[i].shaderKeywordSet.GetShaderKeywords()); 
                Debug.Log("Found keyword DEBUG in variant " + i + " of shader " + shader);
                Debug.Log("Keyword set: " + foundKeywordSet);
                data.RemoveAt(i);
                --i;
            }
        }
    }
}
```

### Public Methods

| Method | Description |
| --- | --- |
| [Disable](Rendering.ShaderKeywordSet.Disable.md) | Disable a specific shader keyword. |
| [Enable](Rendering.ShaderKeywordSet.Enable.md) | Enable a specific shader keyword. |
| [GetShaderKeywords](Rendering.ShaderKeywordSet.GetShaderKeywords.md) | Return an array with all the enabled keywords in the ShaderKeywordSet. |
| [IsEnabled](Rendering.ShaderKeywordSet.IsEnabled.md) | Check whether a specific shader keyword is enabled. |
