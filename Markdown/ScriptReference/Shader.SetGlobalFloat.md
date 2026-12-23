---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalFloat.html"
source_sha256: 02a1ee82078768e52d31be2414aa486b88b53118c02ee4ab5c0eba7142677a01
---

# [Shader](Shader.md).SetGlobalFloat

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalFloat(string name,
float value);
```

## Declaration

```csharp
public static void SetGlobalFloat(int nameID,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global float property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Usually this is used if you have a set of custom shaders that all use
the same "global" float (for example, density of some custom fog type).
Then you can set the global property from script and don't have to setup
the same float in all materials.  
  
Additional resources: [SetGlobalColor](Shader.SetGlobalColor.md), [SetGlobalTexture](Shader.SetGlobalTexture.md); [Material](Material.md) class, [ShaderLab documentation](../Manual/Shaders.md).  
  
The following example sets the global float property `_MyFloat` to `1` in all shaders.

```csharp
using UnityEngine;

public class SetGlobalFloatExample : MonoBehaviour
{
    void Start()
    {
        Shader.SetGlobalFloat("_MyFloat", 1.0f);
    }
}
```
