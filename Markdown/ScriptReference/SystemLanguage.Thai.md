---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Thai.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Thai.html"
source_sha256: 70b575032fce59ba78634d199c4b1b620edac7e9b07e4887b1799824ecfe30f4
---

# [SystemLanguage](SystemLanguage.md).Thai

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Thai.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Thai language
        if (Application.systemLanguage == SystemLanguage.Thai)
        {
            //Outputs into console that the system is Thai
            Debug.Log("This system is in Thai. ");
        }
    }
}
```
