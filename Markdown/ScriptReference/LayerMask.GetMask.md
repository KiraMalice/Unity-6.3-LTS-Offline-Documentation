---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LayerMask.GetMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LayerMask.GetMask.html"
source_sha256: 5691f7ab7a5e39bdd5588204a8e8ce8fff15512cd993fc5a812ee5ee75d47d4d
---

# [LayerMask](LayerMask.md).GetMask

## Declaration

```csharp
public static int GetMask(params string[] layerNames);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerNames | List of layer names to convert to a layer mask. |

### Returns

**int**
The layer mask created from the `layerNames`.

### Description

Given a set of layer names as defined by either a Builtin or a User Layer in the [Tags and Layers manager](../Manual/class-TagManager.md), returns the equivalent layer mask for all of them.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Debug.Log(LayerMask.GetMask("UserLayerA", "UserLayerB"));
    }
}
```

**Note:** Suppose `UserLayerA` and `UserLayerB` are the tenth and eleventh layers.
These will have a User Layer values of 10 and 11. To obtain their layer mask value
their names can be passed into [GetMask](LayerMask.GetMask.md). The argument can either be a
list of their names or an array of strings storing their names. In this case the
return value will be 2^10 + 2^11 = 3072.
