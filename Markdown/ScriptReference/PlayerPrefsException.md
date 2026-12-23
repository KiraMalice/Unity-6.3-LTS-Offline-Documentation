---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerPrefsException.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerPrefsException.html"
source_sha256: ac34555e6b1f73c4501544b8f7063cad5013821e0c95901c9f81a25ad588a61f
---

# PlayerPrefsException

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Exceptions thrown by [PlayerPrefs](PlayerPrefs.md) when it can't store a preference value.

[PlayerPrefs.SetInt](PlayerPrefs.SetInt.md), [PlayerPrefs.SetFloat](PlayerPrefs.SetFloat.md), and [PlayerPrefs.SetString](PlayerPrefs.SetString.md) throw this exception if Unity can't write a value to the platform's preference storage.  
  
The reason for the failure depends on the platform. For example, on Windows Unity stores preferences in the registry. A write fails if Unity can't create or open the application's registry key, or if the registry rejects the value. Unity throws this exception in the Editor and Player builds, so catch it when your script writes preferences.  
  
Additional resources: [PlayerPrefs](PlayerPrefs.md), [PlayerPrefs.Save](PlayerPrefs.Save.md), [PlayerPrefs.DeleteAll](PlayerPrefs.DeleteAll.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // create a one megabyte character string
        string s16 = "0123456789abcdef";
        string s1024 = "";
        for (int j = 0; j < 64; j++)
            s1024 += s16;
        string s1024x1024 = "";
        for (int i  = 0; i < 1024; i++)
            s1024x1024 += s1024;

        // try to save the string
        try
        {
            PlayerPrefs.SetString("fail", s1024x1024);
        }
        // handle the error
        catch (System.Exception err)
        {
            Debug.Log("Got: " + err);
        }
    }
}
```
