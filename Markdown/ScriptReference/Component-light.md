---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-light.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-light.html"
source_sha256: 41e8c075918844f871c2ce634edd5e7c645c0ff7a9c8c450745a68071b0e40ff
---

**Removed**

# [Component](Component.md).light

## Declaration

```csharp
Obsolete 

public Component light;
```

### Description

The [Light](Light.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<Light>().range = 10;
    }
}
```
