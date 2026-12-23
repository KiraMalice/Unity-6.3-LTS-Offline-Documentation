---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-root.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-root.html"
source_sha256: bb782d87112d3a6b8337a8f2ccec410e33193ad3589bec2de38e37d581e88f25
---

# [TransformHandle](TransformHandle.md).root

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public TransformHandle root;
```

### Description

Returns the topmost transform in the hierarchy.

(This never returns TransformHandle.None, if this TransformHandle doesn't have a parent it returns itself.)

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public GameObject Other;

    // Dos this have the same root as other transform?
    void Start()
    {
        if (Other.transformHandle.root != transformHandle.root)
        {
            print("The objects are not in the same hierarchy");
        }
    }
}
```
