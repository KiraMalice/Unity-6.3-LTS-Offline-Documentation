---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.UnEscapeURL.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.UnEscapeURL.html"
source_sha256: c3e6d942db559dbba176fb5bf4f7d3a0492d2b4eb7e23bb4e39ae36c2555bb35
---

# [UnityWebRequest](Networking.UnityWebRequest.md).UnEscapeURL

## Declaration

```csharp
public static string UnEscapeURL(string s);
```

## Declaration

```csharp
public static string UnEscapeURL(string s,
Encoding e);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | A string containing escaped characters. |
| e | The text encoding to use. |

### Description

Converts URL-friendly escape sequences back to normal text.

Certain text characters have special meanings when present in URLs. If you need to include those characters in URL parameters then you must represent them with escape sequences. This function takes a string containing these escape sequences and converts them back to normal text.
See Also: [UnityWebRequest.EscapeURL](Networking.UnityWebRequest.EscapeURL.md).

```csharp
using UnityEngine;
using UnityEngine.Networking;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        string plainName = UnityWebRequest.UnEscapeURL("Fish+%26+Chips");
    }
}
```
