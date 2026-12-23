---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.GetChild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.GetChild.html"
source_sha256: ed1c1f9701fe10a863527672a596b2b31b085a1f5b515e2218fbf9120ac0af99
---

# [Transform](Transform.md).GetChild

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Transform GetChild(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the child transform to return. Must be smaller than Transform.childCount. |

### Returns

**Transform**
Transform child by index.

### Description

Returns a transform child by index.

If the transform has no child, or the index argument has a value greater than the number of children then an error will be generated. In this case "Transform child out of bounds" error will be given. The number of children can be provided by [childCount](Transform-childCount.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Transform meeple;
    public GameObject grandChild;

    public void Example()
    {
        //Assigns the transform of the first child of the Game Object this script is attached to.
        meeple = this.gameObject.transform.GetChild(0);

        //Assigns the first child of the first child of the Game Object this script is attached to.
        grandChild = this.gameObject.transform.GetChild(0).GetChild(0).gameObject;
    }
}
```
