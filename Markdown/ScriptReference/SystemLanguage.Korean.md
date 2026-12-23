---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Korean.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Korean.html"
source_sha256: 7e2213056675c82c939336e8271240b4592d03d2421f71c5febe5bee558d0686
---

# [SystemLanguage](SystemLanguage.md).Korean

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Korean.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Korean language
        if (Application.systemLanguage == SystemLanguage.Korean)
        {
            //Outputs into console that the system is Korean
            Debug.Log("This system is in Korean. ");
        }
    }
}
```
