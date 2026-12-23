---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LayerMask.LayerToName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LayerMask.LayerToName.html"
source_sha256: 0bbee8181a5a52c3cbdd68ebbe98f27f562b0d77a872d947b77774c0f28acd75
---

# [LayerMask](LayerMask.md).LayerToName

## Declaration

```csharp
public static string LayerToName(int layer);
```

### Description

Given a layer number, returns the name of the layer as defined in either a Builtin or a User Layer in the [Tags and Layers manager](../Manual/class-TagManager.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints the name of the layer 1

        Debug.Log(LayerMask.LayerToName(1));
    }
}
```

**Note:** [LayerToName](LayerMask.LayerToName.md) takes an integer argument. This argument selects the
name of Layer and returns it. The layers are listed in the inspector. As an
example assume User Layer 13 has a string. This string can be accessed by calling
[LayerToName](LayerMask.LayerToName.md) with the value 2^13, which is 8192.
