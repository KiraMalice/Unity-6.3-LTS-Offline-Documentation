---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SortingLayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SortingLayer.html"
source_sha256: a09f1899cabd359034d2a9a8f4780d9580bdbd0945f79a01a4003c70b527f36f
---

# SortingLayer

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

SortingLayer allows you to set the render order of multiple sprites easily. There is always a default SortingLayer named "Default" which all sprites are added to initially. Added more SortingLayers to easily control the order of rendering of groups of sprites. Layers can be ordered before or after the default layer.

Additional resources: [Tags and Layers](../Manual/class-TagManager.md).

### Static Properties

| Property | Description |
| --- | --- |
| [layers](SortingLayer-layers.md) | Returns all the layers defined in this project. |
| [onLayerAdded](SortingLayer-onLayerAdded.md) | Delegate for sorting layer events when a layer is added. |
| [onLayerRemoved](SortingLayer-onLayerRemoved.md) | Delegate for sorting layer events when a layer is removed. |

### Properties

| Property | Description |
| --- | --- |
| [id](SortingLayer-id.md) | This is the unique id assigned to the layer. It is not an ordered running value and it should not be used to compare with other layers to determine the sorting order. |
| [name](SortingLayer-name.md) | Returns the name of the layer as defined in the TagManager. |
| [value](SortingLayer-value.md) | This is the relative value that indicates the sort order of this layer relative to the other layers. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetLayerValueFromID](SortingLayer.GetLayerValueFromID.md) | Returns the final sorting layer value. To determine the sorting order between the various sorting layers, use this method to retrieve the final sorting value and use CompareTo to determine the order. |
| [GetLayerValueFromName](SortingLayer.GetLayerValueFromName.md) | Returns the final sorting layer value. Additional resources: GetLayerValueFromID. |
| [IDToName](SortingLayer.IDToName.md) | Returns the unique id of the layer. Will return "<unknown layer>" if an invalid id is given. |
| [IsValid](SortingLayer.IsValid.md) | Returns true if the id provided is a valid layer id. |
| [NameToID](SortingLayer.NameToID.md) | Returns the id given the name. Will return 0 if an invalid name was given. |

### Delegates

| Delegate | Description |
| --- | --- |
| [LayerCallback](SortingLayer.LayerCallback.md) | Calls the methods in its invocation list when a sorting layer is added or removed. |
