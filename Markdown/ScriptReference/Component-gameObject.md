---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-gameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-gameObject.html"
source_sha256: 14827db29635ff74724f4b176cab975d2180cfc9456d0cbe0ca593d6bea65705
---

# [Component](Component.md).gameObject

## Declaration

```csharp
public GameObject gameObject;
```

### Description

The game object this component is attached to. A component is always attached to a game object.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        print(gameObject.name);
    }
}
```
