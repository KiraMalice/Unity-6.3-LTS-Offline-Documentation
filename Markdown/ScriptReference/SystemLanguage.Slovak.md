---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Slovak.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Slovak.html"
source_sha256: 86bdae2b1c01bc80328550cba14dc2c2549567bee674c149c719a4920904dd5d
---

# [SystemLanguage](SystemLanguage.md).Slovak

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Slovak.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Slovak language
        if (Application.systemLanguage == SystemLanguage.Slovak)
        {
            //Outputs into console that the system is Slovak
            Debug.Log("This system is in Slovak. ");
        }
    }
}
```
