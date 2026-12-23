---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerBuffer-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerBuffer-ctor.html"
source_sha256: 2bceba76d3ee3c65cef9ff5bfd56c6e7da8a78fc343e73ead32507d753541579
---

# DownloadHandlerBuffer Constructor

## Declaration

```csharp
public DownloadHandlerBuffer();
```

### Description

Default constructor.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Networking;

public class Example : MonoBehaviour
{
    IEnumerator Start()
    {
        using (var uwr = new UnityWebRequest("https://unity3d.com/", UnityWebRequest.kHttpVerbGET))
        {
            uwr.downloadHandler = new DownloadHandlerBuffer();
            yield return uwr.SendWebRequest();
            Debug.Log(uwr.downloadHandler.text);
        }
    }
}
```
