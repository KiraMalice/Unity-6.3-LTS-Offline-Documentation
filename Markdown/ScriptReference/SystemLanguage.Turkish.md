---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Turkish.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Turkish.html"
source_sha256: 52c89067c01915dac1b99d92fe4b281c7039a32ac766b27db7765a99c7ca5cc7
---

# [SystemLanguage](SystemLanguage.md).Turkish

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Turkish.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Turkish language
        if (Application.systemLanguage == SystemLanguage.Turkish)
        {
            //Outputs into console that the system is Turkish
            Debug.Log("This system is in Turkish. ");
        }
    }
}
```
