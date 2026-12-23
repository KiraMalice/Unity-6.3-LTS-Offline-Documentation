---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject-audio.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject-audio.html"
source_sha256: a2740fffbed96af7ce894108404b2f12d9429312327a0280df8b571f21cd8c81
---

**Removed**

# [GameObject](GameObject.md).audio

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
Obsolete 

public Component audio;
```

### Description

The [AudioSource](AudioSource.md) attached to this GameObject (Read Only). (Null if there is none attached).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        gameObject.GetComponent<AudioSource>().Play();
    }
}
```
