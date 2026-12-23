---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LayerMask.NameToLayer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LayerMask.NameToLayer.html"
source_sha256: abb8757e90219f32e74825130f16058de2ce50557fb1af3a4777f129a473c477
---

# [LayerMask](LayerMask.md).NameToLayer

## Declaration

```csharp
public static int NameToLayer(string layerName);
```

### Description

Given a layer name, returns the layer index as defined by either a Builtin or a User Layer in the [Tags and Layers manager](../Manual/class-TagManager.md).

Returns -1 if not found.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Debug.Log(LayerMask.NameToLayer("TransparentFX"));
    }
}
```
