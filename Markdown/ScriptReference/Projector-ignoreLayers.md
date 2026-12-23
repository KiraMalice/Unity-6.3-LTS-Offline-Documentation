---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Projector-ignoreLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Projector-ignoreLayers.html"
source_sha256: 3746d207ea7751536192234c0472c35bf8d39dd51609b974abcc8e2bfb8839fe
---

# [Projector](Projector.md).ignoreLayers

[Switch to Manual](../Manual/class-Projector.md "Go to Projector Component in the Manual")

## Declaration

```csharp
public int ignoreLayers;
```

### Description

Which object layers are ignored by the projector.

See [layer mask](../Manual/Layers.md).  
  
By default this is zero - i.e. no layers are ignored. Each set bit
in `ignoreLayers` will make this layer not affected by the projector.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Projector proj = GetComponent<Projector>();
        // Make the projector ignore Default (0) layer
        proj.ignoreLayers = (1 << 0);
    }
}
```

Additional resources: [projector component](../Manual/class-Projector.md), [Layers](../Manual/Layers.md).
