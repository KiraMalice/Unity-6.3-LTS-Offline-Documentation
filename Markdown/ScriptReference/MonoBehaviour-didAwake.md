---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour-didAwake.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour-didAwake.html"
source_sha256: b2c947d772851957cb95412d9ac8be375426bab424db2e1bd700a27c09d9c36d
---

# [MonoBehaviour](MonoBehaviour.md).didAwake

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public bool didAwake;
```

### Description

Returns a boolean value which represents if Awake was called.

```csharp
using UnityEngine;

public class NewBehaviourScript : MonoBehaviour
{
    void Awake()
    {
        // Code is within Awake, therefore will print 'true', as Awake was called.
        Debug.Log(this.didAwake);
    }

    void Start()
    {
        // Will print 'true', as Start is called after Awake.
        Debug.Log(this.didAwake);
    }
}
```
