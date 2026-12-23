---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.SetColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.SetColor.html"
source_sha256: 7c37c9ee38f30544546684dc8f25d6ae05ac612bd6aa962fc5ca146a1ff4d141
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).SetColor

## Declaration

```csharp
public void SetColor(string name,
Color value);
```

## Declaration

```csharp
public void SetColor(int nameID,
Color value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property. |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| value | The [Color](Color.md) value to set. |

### Description

Set a color property.

Adds a property to the block. If a color property with the given name already exists, the old value is replaced.  
  
The method assumes that the color value is in sRGB space. The method converts the value to linear color space if the active project color space is linear.  
  
if you switch between color spaces in your project, Unity does not convert color values automatically. You need to handle the conversion yourself.  
  
The `SetColor` method does not support setting HDR colors directly.  
  
To set HDR colors, use [MaterialPropertyBlock.SetVector](MaterialPropertyBlock.SetVector.md) instead, passing a [Vector4](Vector4.md) where the RGB components represent the HDR color and the W component is the alpha value.

```csharp
using UnityEngine;

// Draws 3 meshes with the same material but with different colors.
using UnityEngine;
public class ExampleClass : MonoBehaviour
{
    public Mesh mesh;
    public Material material;
    private MaterialPropertyBlock block;

    void Start()
    {
        block = new MaterialPropertyBlock();
    }

    void Update()
    {
        // setup render params
        RenderParams rp = new RenderParams(material) {matProps = block};

        // red mesh
        block.SetColor("_Color", Color.red);
        Graphics.RenderMesh(rp, mesh, 0, Matrix4x4.Translate(new Vector3(0, 0, 0)));

        // green mesh
        block.SetColor("_Color", Color.green);
        Graphics.RenderMesh(rp, mesh, 0, Matrix4x4.Translate(new Vector3(5, 0, 0)));

        // blue mesh
        block.SetColor("_Color", Color.blue);
        Graphics.RenderMesh(rp, mesh, 0, Matrix4x4.Translate(new Vector3(-5, 0, 0)));
    }
}
```

Function variant that takes `nameID` is faster. If you are changing properties with the same name repeatedly,
use [Shader.PropertyToID](Shader.PropertyToID.md) to get unique identifier for the name, and pass the identifier to SetColor.

```csharp
using UnityEngine;

// Draws 3 meshes with the same material but with different colors.
using UnityEngine;
public class ExampleClass : MonoBehaviour
{
    public Mesh mesh;
    public Material material;
    private MaterialPropertyBlock block;

    void Start()
    {
        block = new MaterialPropertyBlock();
    }

    void Update()
    {
        // setup render params
        RenderParams rp = new RenderParams(material) {matProps = block};

        // red mesh
        block.SetColor("_Color", Color.red);
        Graphics.RenderMesh(rp, mesh, 0, Matrix4x4.Translate(new Vector3(0, 0, 0)));

        // green mesh
        block.SetColor("_Color", Color.green);
        Graphics.RenderMesh(rp, mesh, 0, Matrix4x4.Translate(new Vector3(5, 0, 0)));

        // blue mesh
        block.SetColor("_Color", Color.blue);
        Graphics.RenderMesh(rp, mesh, 0, Matrix4x4.Translate(new Vector3(-5, 0, 0)));
    }
}
```

Additional resources: [SetFloat](MaterialPropertyBlock.SetFloat.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetMatrix](MaterialPropertyBlock.SetMatrix.md), [SetTexture](MaterialPropertyBlock.SetTexture.md).
