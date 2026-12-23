---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WaitForSecondsRealtime-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WaitForSecondsRealtime-ctor.html"
source_sha256: e84ac3bf9b4e44780e4954f938650b0e7d5cadf802b0b9b39c786eaa33c59cbc
---

# WaitForSecondsRealtime Constructor

## Declaration

```csharp
public WaitForSecondsRealtime(float time);
```

### Description

Creates a yield instruction to wait for a given number of seconds using unscaled time.

```csharp
using UnityEngine;
using System.Collections;

public class WaitForSecondsExample : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(Example());
    }

    IEnumerator Example()
    {
        print(Time.time);
        yield return new WaitForSecondsRealtime(5);
        print(Time.time);
    }
}
```
