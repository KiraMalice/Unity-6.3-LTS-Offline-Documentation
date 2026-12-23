---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetFloat.html"
source_sha256: 7826781a979b58608af7149133ccf2c323fc9a2bbc58b33b6a16683daa9aad78
---

# [Material](Material.md).GetFloat

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public float GetFloat(string name);
```

## Declaration

```csharp
public float GetFloat(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a named float value.

Additional resources: [SetFloat](Material.SetFloat.md), [Materials](../Manual/Materials.md), [ShaderLab documentation](../Manual/Shaders.md), [Shader.PropertyToID](Shader.PropertyToID.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Renderer rend = GetComponent<Renderer> ();
        rend.material.shader = Shader.Find("Specular");
        print(rend.material.GetFloat("_Shininess"));
    }
}
```
