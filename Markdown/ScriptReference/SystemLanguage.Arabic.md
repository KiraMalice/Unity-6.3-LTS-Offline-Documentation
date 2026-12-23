---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Arabic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Arabic.html"
source_sha256: 472ebe291ef65b3fd7b698288092986ada4e98cd86e68a9b44bd3a763bf31aa4
---

# [SystemLanguage](SystemLanguage.md).Arabic

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Arabic.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Arabic language
        if (Application.systemLanguage == SystemLanguage.Arabic)
        {
            //Outputs into console that the system is Arabic
            Debug.Log("This system is in Arabic. ");
        }
    }
}
```
