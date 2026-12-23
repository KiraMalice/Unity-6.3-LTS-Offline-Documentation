---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.Clear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.Clear.html"
source_sha256: f9960c2f884b6ff65aa36af07e58d70aaad4eca5c2d7822dce5d706d897ee2ff
---

# [MaterialPropertyBlock](MaterialPropertyBlock.md).Clear

## Declaration

```csharp
public void Clear();
```

### Description

Clear material property values.

[Graphics.RenderMesh](Graphics.RenderMesh.md) copies the passed property block, so the most efficient way of using it is
to create one block and reuse it for all DrawMesh calls. Use [Clear](MaterialPropertyBlock.Clear.md) to clear block's values,
and [SetFloat](MaterialPropertyBlock.SetFloat.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetColor](MaterialPropertyBlock.SetColor.md), [SetMatrix](MaterialPropertyBlock.SetMatrix.md) to add values.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Mesh aMesh;
    Material aMaterial = new Material(Shader.Find("VertexLit"));

    void Update()
    {
        MaterialPropertyBlock materialProperty = new MaterialPropertyBlock();

        // Clear any property and add a red color
        materialProperty.Clear();
        materialProperty.SetColor("_Color", Color.red);
        Graphics.DrawMesh(aMesh, new Vector3(5, 0, 0),
            Quaternion.identity, aMaterial, 0, null, 0, materialProperty);

        // Clear any property and add a green color
        materialProperty.Clear();
        materialProperty.SetColor("_Color", Color.green);
        Graphics.DrawMesh(aMesh, new Vector3(-5, 0, 0),
            Quaternion.identity, aMaterial, 0, null, 0, materialProperty);
    }
}
```
