---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialPropertyBlock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialPropertyBlock.html"
source_sha256: c08e72ef5c190d5a23d7fa7900030729b1da1438ad806814dfa2d67d0ff2a841
---

# MaterialPropertyBlock

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A block of material values to apply.

MaterialPropertyBlock is used by [Graphics.RenderMesh](Graphics.RenderMesh.md) and [Renderer.SetPropertyBlock](Renderer.SetPropertyBlock.md). Use
it in situations where you want to draw
multiple objects with the same material, but slightly different properties. For example, if you
want to slightly change the color of each mesh drawn. Changing the render state is not supported.  
  
Unity's terrain engine uses MaterialPropertyBlock to draw trees; all of them use the
same material, but each tree has different color, scale & wind factor.  
  
The block passed to [Graphics.RenderMesh](Graphics.RenderMesh.md) or [Renderer.SetPropertyBlock](Renderer.SetPropertyBlock.md) is copied, so the most efficient way of using it is
to create one block and reuse it for all DrawMesh calls. Use [SetFloat](MaterialPropertyBlock.SetFloat.md), [SetVector](MaterialPropertyBlock.SetVector.md), [SetColor](MaterialPropertyBlock.SetColor.md), [SetMatrix](MaterialPropertyBlock.SetMatrix.md), [SetTexture](MaterialPropertyBlock.SetTexture.md), [SetBuffer](MaterialPropertyBlock.SetBuffer.md) to add or replace values.  
  
Note that this is not compatible with [SRP Batcher](../Manual/SRPBatcher.md). Using this in the Universal Render Pipeline (URP), High Definition Render Pipeline (HDRP) or a custom render pipeline based on the Scriptable Render Pipeline (SRP) will likely result in a drop in performance.  
  
The following example creates 10 GameObjects with random colors using `MaterialPropertyBlock`. To use the example, attach a prefab to the `myPrefab` property.  
  
Additional resources: [Graphics.RenderMesh](Graphics.RenderMesh.md), [Material](Material.md).

```csharp
using UnityEngine;

public class CreateTenGameObjects : MonoBehaviour
{
    public GameObject myPrefab;

    void Start()
    {
        // Loop through 10 GameObjects
        for (int i = 0; i < 10; i++)
        {
            // Instantiate a new GameObject at a unique position
            GameObject newObject = Instantiate(myPrefab, new Vector3(i * 2f, 0, 0), Quaternion.identity);

            // Create a new MaterialPropertyBlock
            MaterialPropertyBlock propertyBlock = new MaterialPropertyBlock();

            // Set a random color in the MaterialPropertyBlock
            propertyBlock.SetColor("_Color", Random.ColorHSV());

            // Apply the MaterialPropertyBlock to the GameObject
            newObject.GetComponent<MeshRenderer>().SetPropertyBlock(propertyBlock);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [isEmpty](MaterialPropertyBlock-isEmpty.md) | Is the material property block empty? (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [Clear](MaterialPropertyBlock.Clear.md) | Clear material property values. |
| [CopyProbeOcclusionArrayFrom](MaterialPropertyBlock.CopyProbeOcclusionArrayFrom.md) | This function copies the entire source array into a Vector4 property array named unity\_ProbesOcclusion for use with instanced Shadowmask rendering. |
| [CopySHCoefficientArraysFrom](MaterialPropertyBlock.CopySHCoefficientArraysFrom.md) | This function converts and copies the entire source array into 7 Vector4 property arrays named unity\_SHAr, unity\_SHAg, unity\_SHAb, unity\_SHBr, unity\_SHBg, unity\_SHBb and unity\_SHC for use with instanced light probe rendering. |
| [GetColor](MaterialPropertyBlock.GetColor.md) | Get a color from the property block. |
| [GetFloat](MaterialPropertyBlock.GetFloat.md) | Get a float from the property block. |
| [GetFloatArray](MaterialPropertyBlock.GetFloatArray.md) | Get a float array from the property block. |
| [GetInt](MaterialPropertyBlock.GetInt.md) | This method is deprecated. Use GetFloat or GetInteger instead. |
| [GetInteger](MaterialPropertyBlock.GetInteger.md) | Get an integer from the property block. |
| [GetMatrix](MaterialPropertyBlock.GetMatrix.md) | Get a matrix from the property block. |
| [GetMatrixArray](MaterialPropertyBlock.GetMatrixArray.md) | Get a matrix array from the property block. |
| [GetTexture](MaterialPropertyBlock.GetTexture.md) | Get a texture from the property block. |
| [GetVector](MaterialPropertyBlock.GetVector.md) | Get a vector from the property block. |
| [GetVectorArray](MaterialPropertyBlock.GetVectorArray.md) | Get a vector array from the property block. |
| [HasBuffer](MaterialPropertyBlock.HasBuffer.md) | Checks if MaterialPropertyBlock has the ComputeBuffer property with the given name or name ID. To set the property, use SetBuffer. |
| [HasColor](MaterialPropertyBlock.HasColor.md) | Checks if MaterialPropertyBlock has the Color property with the given name or name ID. To set the property, use SetColor. |
| [HasConstantBuffer](MaterialPropertyBlock.HasConstantBuffer.md) | Checks if MaterialPropertyBlock has the ConstantBuffer property with the given name or name ID. To set the property, use SetConstantBuffer. |
| [HasFloat](MaterialPropertyBlock.HasFloat.md) | Checks if MaterialPropertyBlock has the Float property with the given name or name ID. To set the property, use SetFloat. |
| [HasInt](MaterialPropertyBlock.HasInt.md) | This method is deprecated. Use HasFloat or HasInteger instead. |
| [HasInteger](MaterialPropertyBlock.HasInteger.md) | Checks if MaterialPropertyBlock has the Integer property with the given name or name ID. To set the property, use SetInteger. |
| [HasMatrix](MaterialPropertyBlock.HasMatrix.md) | Checks if MaterialPropertyBlock has the Matrix property with the given name or name ID. This also works with the Matrix Array property. To set the property, use SetMatrix. |
| [HasProperty](MaterialPropertyBlock.HasProperty.md) | Checks if MaterialPropertyBlock has the property with the given name or name ID. To set the property, use one of the Set methods for MaterialPropertyBlock. |
| [HasTexture](MaterialPropertyBlock.HasTexture.md) | Checks if MaterialPropertyBlock has the Texture property with the given name or name ID. To set the property, use SetTexture. |
| [HasVector](MaterialPropertyBlock.HasVector.md) | Checks if MaterialPropertyBlock has the Vector property with the given name or name ID. This also works with the Vector Array property. To set the property, use SetVector. |
| [SetBuffer](MaterialPropertyBlock.SetBuffer.md) | Set a buffer property. |
| [SetColor](MaterialPropertyBlock.SetColor.md) | Set a color property. |
| [SetConstantBuffer](MaterialPropertyBlock.SetConstantBuffer.md) | Sets a ComputeBuffer or GraphicsBuffer as a named constant buffer for the MaterialPropertyBlock. |
| [SetFloat](MaterialPropertyBlock.SetFloat.md) | Set a float property. |
| [SetFloatArray](MaterialPropertyBlock.SetFloatArray.md) | Set a float array property. |
| [SetInt](MaterialPropertyBlock.SetInt.md) | This method is deprecated. Use SetFloat or SetInteger instead. |
| [SetInteger](MaterialPropertyBlock.SetInteger.md) | Adds a property to the block. If an integer property with the given name already exists, the old value is replaced. |
| [SetMatrix](MaterialPropertyBlock.SetMatrix.md) | Set a matrix property. |
| [SetMatrixArray](MaterialPropertyBlock.SetMatrixArray.md) | Set a matrix array property. |
| [SetTexture](MaterialPropertyBlock.SetTexture.md) | Set a texture property. |
| [SetVector](MaterialPropertyBlock.SetVector.md) | Set a vector property. |
| [SetVectorArray](MaterialPropertyBlock.SetVectorArray.md) | Set a vector array property. |
