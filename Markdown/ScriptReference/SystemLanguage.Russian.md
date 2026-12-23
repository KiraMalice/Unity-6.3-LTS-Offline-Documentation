---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemLanguage.Russian.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemLanguage.Russian.html"
source_sha256: c61de91a37c3a8b6acbe31b0124cecd9829512e84755af9293718a715f0ac79a
---

# [SystemLanguage](SystemLanguage.md).Russian

## Declaration

```csharp

```

### Description

Indicates that the operating system's language is Russian.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //This checks if your computer's operating system is in the Russian language
        if (Application.systemLanguage == SystemLanguage.Russian)
        {
            //Outputs into console that the system is Russian
            Debug.Log("This system is in Russian. ");
        }
    }
}
```
