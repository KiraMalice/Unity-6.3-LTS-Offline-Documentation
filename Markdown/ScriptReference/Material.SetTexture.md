---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.SetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.SetTexture.html"
source_sha256: 2f5648b3f49a95bc0be44d651a1d691acf88d220856626f03e288caeca974d66
---

# [Material](Material.md).SetTexture

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void SetTexture(string name,
Texture value);
```

## Declaration

```csharp
public void SetTexture(int nameID,
Texture value);
```

## Declaration

```csharp
public void SetTexture(string name,
RenderTexture value,
Rendering.RenderTextureSubElement element);
```

## Declaration

```csharp
public void SetTexture(int nameID,
RenderTexture value,
Rendering.RenderTextureSubElement element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | Property name ID, use [Shader.PropertyToID](Shader.PropertyToID.md) to get it. |
| name | Property name, e.g. "\_MainTex". |
| value | Texture to set. |
| element | Optional parameter that specifies the type of data to set from the RenderTexture. |

### Description

Sets a named texture.

Many shaders use more than one texture. Use SetTexture to change the texture (identified by shader property name, or unique property name ID).  
  
When setting textures on materials using the Standard Shader, you should be aware that you may need to use [EnableKeyword](Material.EnableKeyword.md) to enable features of the shader that were not previously in use. For more detail, read [Accessing Materials via Script](../Manual/MaterialsAccessingViaScript.md).  
  
Common texture names used by Unity's builtin shaders:   
`"_MainTex"` is the main diffuse texture. This can also be accessed via [mainTexture](Material-mainTexture.md) property.   
`"_BumpMap"` is the normal map.  
  
The shader properties also show some of the keywords needed to set the Texture of a Material. To see this, go to your Material and right click on the **Shader** dropdown at the top. Next, pick **Select Shader**.  
  
By specifying a `RenderTextureSubElement`, you can indicate which type of data to set from the RenderTexture. The possible options are: [RenderTextureSubElement.Color](Rendering.RenderTextureSubElement.Color.md), [RenderTextureSubElement.Depth](Rendering.RenderTextureSubElement.Depth.md), and [RenderTextureSubElement.Stencil](Rendering.RenderTextureSubElement.Stencil.md).  
  
Additional resources: [mainTexture](Material-mainTexture.md) property, [GetTexture](Material.GetTexture.md), [Shader.PropertyToID](Shader.PropertyToID.md), [Properties in Shader Programs](../Manual/SL-PropertiesInPrograms.md), [RenderTextureSubElement](Rendering.RenderTextureSubElement.md).

```csharp
//Attach this script to your GameObject (make sure it has a Renderer component)
//Click on the GameObject. Attach your own Textures in the GameObject’s Inspector.

//This script takes your GameObject’s material and changes its Normal Map, Albedo, and Metallic properties to the Textures you attach in the GameObject’s Inspector. This happens when you enter Play Mode

using UnityEngine;

public class Example : MonoBehaviour {

    //Set these Textures in the Inspector
    public Texture m_MainTexture, m_Normal, m_Metal;
    Renderer m_Renderer;

    // Use this for initialization
    void Start () {
        //Fetch the Renderer from the GameObject
        m_Renderer = GetComponent<Renderer> ();

        //Make sure to enable the Keywords
        m_Renderer.material.EnableKeyword ("_NORMALMAP");
        m_Renderer.material.EnableKeyword ("_METALLICGLOSSMAP");

        //Set the Texture you assign in the Inspector as the main texture (Or Albedo)
        m_Renderer.material.SetTexture("_MainTex", m_MainTexture);
        //Set the Normal map using the Texture you assign in the Inspector
        m_Renderer.material.SetTexture("_BumpMap", m_Normal);
        //Set the Metallic Texture as a Texture you assign in the Inspector
        m_Renderer.material.SetTexture ("_MetallicGlossMap", m_Metal);
    }
}
```
