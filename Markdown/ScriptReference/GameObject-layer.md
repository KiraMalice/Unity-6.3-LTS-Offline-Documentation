---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-layer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-layer.html"
source_sha256: 1e49f133aafe373a12523519a6897d184e6fb7fa0b582b75c3fb6bb74425eb69
---

# [GameObject](GameObject.md).layer

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public int layer;
```

### Description

Integer identifying the layer the GameObject is assigned to.

This is the standard integer value which identifies the layer, not the [LayerMask](LayerMask.md). You can use layers for selective rendering from cameras or to ignore Raycasts. Unity generates 32 layers, identified by standard integers from 0 to 31, and reserves some layers for its own systems. Refer to  [Create functional layers in Unity](../Manual/create-layers.md) for a list of predefined layers and how to create your own new ones.  
  
To convert this `layer` identifier to a [LayerMask](LayerMask.md), refer to  [Set a layerMask](../Manual/layermask-set.md). To obtain the `string` name of the layer from this `layer` identifier, use [LayerMask.LayerToName](LayerMask.LayerToName.md). Refer to [Layers](../Manual/Layers.md) in the Manual for a comprehensive guide to using layers.

```csharp
// Put the GameObject in the ignore raycast layer (2)

using UnityEngine;

[ExecuteInEditMode]
public class ExampleClass : MonoBehaviour
{
    void Awake()
    {
        //gameObject.layer uses only integers, but we can turn a layer name into a layer integer using LayerMask.NameToLayer()
        int LayerIgnoreRaycast = LayerMask.NameToLayer("Ignore Raycast");
        gameObject.layer = LayerIgnoreRaycast;
        Debug.Log("Current layer: " + gameObject.layer);
    }
}
```

Additional resources: [LayerMask](LayerMask.md)
