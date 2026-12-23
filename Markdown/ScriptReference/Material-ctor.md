---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-ctor.html"
source_sha256: a92c9dda38b57495414e48da92c985b484da4a9ac9ae7df249225a76d0c2da17
---

# Material Constructor

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Material(Shader shader);
```

## Declaration

```csharp
public Material(Material source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Create a material with a given [Shader](Shader.md). |
| source | Create a material by copying all properties from another material. |

### Description

Create a temporary Material.

If you have a script which implements a custom special effect, you implement all the graphic setup
using shaders & materials. Use this function to create a custom shader & material inside your script.
After creating the material, use [SetColor](Material.SetColor.md), [SetTexture](Material.SetTexture.md), [SetFloat](Material.SetFloat.md),
[SetVector](Material.SetVector.md), [SetMatrix](Material.SetMatrix.md) to populate the shader property values.  
  
Additional resources: [Materials](../Manual/Materials.md), [Shaders](../Manual/Shaders.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Creates a material from shader and texture references.
    Shader shader;
    Texture texture;
    Color color;

    void Start()
    {
        Renderer rend = GetComponent<Renderer> ();

        rend.material = new Material(shader);
        rend.material.mainTexture = texture;
        rend.material.color = color;
    }
}
```

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Creates a cube and assigns a material with a builtin Specular shader.
    void Start()
    {
        GameObject cube = GameObject.CreatePrimitive(PrimitiveType.Cube);
        Renderer rend = cube.GetComponent<Renderer> ();
        rend.material = new Material(Shader.Find("Specular"));
    }
}
```
