---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour-didStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour-didStart.html"
source_sha256: 96506cfade5a9f37dc5ef70c2509dfa8c52b1f566691ff56408177935173d7cc
---

# [MonoBehaviour](MonoBehaviour.md).didStart

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public bool didStart;
```

### Description

Returns a boolean value which represents if Start was called.

```csharp
using UnityEngine;

public class NewBehaviourScript : MonoBehaviour
{
    void Awake()
    {
        // Awake gets called before Start, therefore will print 'false'.
        Debug.Log(this.didStart);
    }

    void Start()
    {
        // Code is within Start, therefore will print 'true', as Start was called.
        Debug.Log(this.didStart);
    }
}
```
