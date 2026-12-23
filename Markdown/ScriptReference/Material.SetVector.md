---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetVector.html"
source_sha256: 12f3708d9974bb931c0b8eda9e775be3330b859f9d32d0510f8712cb5c59f368
---

# [Material](Material.md).SetVector

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetVector(string name,
Vector4 value);
```

## Declaration

```csharp
public void SetVector(int nameID,
Vector4 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_WaveAndDistance". |
| value | Vector value to set. |

### Description

Sets a value for a named vector in the material.

Four component vectors and colors are the same in Unity shaders. `SetVector` does almost exactly the same
as [SetColor](Material.SetColor.md) just the input data type is different (`xyzw` in the vector becomes `rgba` in the color).
The only difference is that color values are be converted from sRGB to Linear value, when using linear color space
(see [properties in shader programs](../Manual/SL-PropertiesInPrograms.md)).  
  
You can also use SetVector to assign values to float2 or float3 properties defined in the shader.  
  
Additional resources: [SetColor](Material.SetColor.md), [GetVector](Material.GetVector.md), [Shader.PropertyToID](Shader.PropertyToID.md), [Properties in Shader Programs](../Manual/SL-PropertiesInPrograms.md).

```csharp
using UnityEngine;

public class SetVectorExample : MonoBehaviour
{
    public Material targetMaterial;

    void Start()
    {
        Vector4 customVector = new Vector4(1.0f, 0.5f, 0.0f, 1.0f);

        // Set the vector to a shader property named "_CustomVector"
        targetMaterial.SetVector("_CustomVector", customVector);
    }
}
```
