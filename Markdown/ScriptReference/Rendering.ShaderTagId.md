---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderTagId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderTagId.html"
source_sha256: fc8a4e5fe11a21331270dae1472e6c42316b0f250eedbb424f1185769f605b20
---

# ShaderTagId

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Unique identifier for a shader tag name or value.

Refers to either the name or value of a [SubShader](../Manual/SL-SubShaderTags.md) or [Pass](../Manual/SL-PassTags.md) tag.
This struct is used as an efficient representation of a "unique" tag string, meaning that two `ShaderTagId`s referring from the same string are equal.  
  
Additional resources: [DrawingSettings](Rendering.DrawingSettings.md), [RendererListParams](Rendering.RendererListParams.md), [ShaderData.Subshader.FindTagValue](ShaderData.Subshader.FindTagValue.md).

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;

// Adds a new Editor menu item called Example. Select a shader
// asset in the Project window, then select
// Example > PrintLightModeTagExample from the Editor menu. The value of all
// "LightMode" tags present in any pass of the shader will be printed to
// the console.
public class PrintLightModeTagExample
{
    [MenuItem("Example/PrintLightModeTagExample")]
    static void MenuCallback()
    {
        // If the selected object is a shader...
        if (Selection.activeObject is Shader selectedShader)
        {
            // For each subshader...
            ShaderData selectedShaderData = ShaderUtil.GetShaderData(selectedShader);
            for (int subShaderIndex = 0; subShaderIndex < selectedShaderData.SubshaderCount; ++subShaderIndex)
            {
                // For each pass...
                ShaderData.Subshader subShaderData = selectedShaderData.GetSubshader(subShaderIndex);
                for (int passIndex = 0; passIndex < subShaderData.PassCount; ++passIndex)
                {
                    ShaderData.Pass passData = subShaderData.GetPass(passIndex);

                    // If the pass has a "LightMode" tag, print its value
                    ShaderTagId lightModeValue = passData.FindTagValue(new ShaderTagId("LightMode"));
                    if (lightModeValue != ShaderTagId.none)
                    {
                        Debug.Log($"Pass '{passData.Name}' in SubShader {subShaderIndex} of "
                            + $"Shader '{selectedShader.name}' has LightMode '{lightModeValue.name}'.");
                    }
                }
            }
        }
    }
}
```

### Static Properties

| Property | Description |
| --- | --- |
| [none](Rendering.ShaderTagId-none.md) | Describes a ShaderTagId not referring to any string. |

### Properties

| Property | Description |
| --- | --- |
| [name](Rendering.ShaderTagId-name.md) | Gets the string this ShaderTagId refers to. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShaderTagId](Rendering.ShaderTagId-ctor.md) | Gets or creates a ShaderTagId representing the given string. |

### Public Methods

| Method | Description |
| --- | --- |
| [Equals](Rendering.ShaderTagId.Equals.md) | Checks if this shader tag identifier and the object refer to the same string. |
| [GetHashCode](Rendering.ShaderTagId.GetHashCode.md) | Converts this ShaderTagId to a hash code. |

### Operators

| Operator | Description |
| --- | --- |
| [operator !=](Rendering.ShaderTagId-operator_ne.md) | Checks if two ShaderTagIds aren't equal. |
| [operator ==](Rendering.ShaderTagId-operator_eq.md) | Checks if two ShaderTagIds refer to the same string. |
| [ShaderTagId](Rendering.ShaderTagId-operator_ShaderTagId.md) | Converts a string to a ShaderTagId. |
| [string](Rendering.ShaderTagId-operator_string.md) | Converts a ShaderTagId to a string. |
