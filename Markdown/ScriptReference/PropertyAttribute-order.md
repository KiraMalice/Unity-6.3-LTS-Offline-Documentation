---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PropertyAttribute-order.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PropertyAttribute-order.html"
source_sha256: e4caffff2dc3c4a202831c5da9f73a4596a8fbb36a2c186fd983128e25e850e6
---

# [PropertyAttribute](PropertyAttribute.md).order

## Declaration

```csharp
public int order;
```

### Description

Optional field to specify the order that multiple DecorationDrawers should be drawn in.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    [Space(10, order = 0)]
    [Header("Header with some space around it", order = 1)]
    [Space(40, order = 2)]

    public string playerName = "Unnamed";
}
```
