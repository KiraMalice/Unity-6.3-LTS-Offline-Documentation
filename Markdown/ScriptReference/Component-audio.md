---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component-audio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component-audio.html"
source_sha256: e8e1ecbd36bbef3a07076357cf5ba9bfc22001f069bfdc37c67ce6788e8d595d
---

**Removed**

# [Component](Component.md).audio

## Declaration

```csharp
Obsolete 

public Component audio;
```

### Description

The [AudioSource](AudioSource.md) attached to this [GameObject](GameObject.md). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        GetComponent<AudioSource>().Play();
    }
}
```
