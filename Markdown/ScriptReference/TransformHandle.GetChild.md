---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.GetChild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.GetChild.html"
source_sha256: 388300b56335e747bb84fd6656cb87d3d773c7104dbae377a9f0024a6afabf2d
---

# [TransformHandle](TransformHandle.md).GetChild

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public TransformHandle GetChild(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the child transform to return. Must be smaller than TransformHandle.childCount. |

### Returns

**TransformHandle**
Transform child by index.

### Description

Returns a transform child by index.

If the transform has no child, or the index argument has a value greater than the number of children then an error will be generated. In this case "Transform child out of bounds" error will be given. The number of children can be provided by [childCount](TransformHandle-childCount.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public TransformHandle meeple;
    public TransformHandle grandChild;

    public void Example()
    {
        //Assigns the transform of the first child of the Game Object this script is attached to.
        meeple = this.transformHandle.GetChild(0);

        //Assigns the first child of the first child of the Game Object this script is attached to.
        grandChild = this.transformHandle.GetChild(0).GetChild(0);
    }
}
```
