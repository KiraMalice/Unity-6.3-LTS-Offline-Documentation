---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-particleSystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-particleSystem.html"
source_sha256: c50cc76bd760737852224f84441f3272fbbc69589aee6e61a5563df1414fb5b9
---

**Removed**

# [Component](Component.md).particleSystem

## Declaration

```csharp
Obsolete 

public Component particleSystem;
```

### Description

The [ParticleSystem](ParticleSystem.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<ParticleSystem>().Emit(5);
    }
}
```
