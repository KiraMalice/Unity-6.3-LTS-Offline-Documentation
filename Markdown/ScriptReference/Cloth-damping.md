---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-damping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-damping.html"
source_sha256: 6b827e134a8e8aca725afc57c5b75892193afe7822f001c6a227405f6cfd5418
---

# [Cloth](Cloth.md).damping

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public float damping;
```

### Description

Damp cloth motion.

Set this to damp the motions of a cloth instance. Must be between zero and one.
Setting this to zero will disable cloth damping.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Cloth>().damping = 1;
    }
}
```
