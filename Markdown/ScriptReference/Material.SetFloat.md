---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetFloat.html"
source_sha256: 0d9bb93010900075ad0b78c8b361c1640e796365b92d76f6edd685b883f447f2
---

# [Material](Material.md).SetFloat

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetFloat(string name,
float value);
```

## Declaration

```csharp
public void SetFloat(int nameID,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| value | Float value to set. |
| name | Property name, e.g. "\_Glossiness". |

### Description

Sets a named float value.

When setting values on materials using the Standard Shader, you should be aware that you may need to use [EnableKeyword](Material.EnableKeyword.md) to enable features of the shader that were not previously in use. For more detail, read [Accessing Materials via Script](../Manual/MaterialsAccessingViaScript.md).  
  
Additional resources: [GetFloat](Material.GetFloat.md), [Materials](../Manual/Materials.md), [ShaderLab documentation](../Manual/Shaders.md), [Shader.PropertyToID](Shader.PropertyToID.md), [Properties in Shader Programs](../Manual/SL-PropertiesInPrograms.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Renderer rend;

    void Start()
    {
        rend = GetComponent<Renderer> ();

        // Use the Specular shader on the material
        rend.material.shader = Shader.Find("Specular");
    }

    void Update()
    {
        // Animate the Shininess value
        float shininess = Mathf.PingPong(Time.time, 1.0f);
        rend.material.SetFloat("_Shininess", shininess);
    }
}
```
