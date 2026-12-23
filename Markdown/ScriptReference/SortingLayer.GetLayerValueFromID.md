---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SortingLayer.GetLayerValueFromID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SortingLayer.GetLayerValueFromID.html"
source_sha256: b9d4753e441e7f9383f71df755885ea677bfd3f8d351ecb4015a6952407d195a
---

# [SortingLayer](SortingLayer.md).GetLayerValueFromID

## Declaration

```csharp
public static int GetLayerValueFromID(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The unique value of the sorting layer as returned by any renderer's sortingLayerID property. |

### Returns

**int**
The final sorting value of the layer relative to other layers.

### Description

Returns the final sorting layer value. To determine the sorting order between the various sorting layers, use this method to retrieve the final sorting value and use CompareTo to determine the order.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    int CompareLayer(GameObject rhs, GameObject lhs)
    {
        int rval = SortingLayer.GetLayerValueFromID(rhs.GetComponent<SpriteRenderer>().sortingLayerID);
        int lval = SortingLayer.GetLayerValueFromID(lhs.GetComponent<SpriteRenderer>().sortingLayerID);
        return rval.CompareTo(lval);
    }
}
```

Additional resources: [GetLayerValueFromName](SortingLayer.GetLayerValueFromName.md).
