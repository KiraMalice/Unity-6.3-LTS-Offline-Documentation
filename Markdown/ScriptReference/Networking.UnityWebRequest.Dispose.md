---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.Dispose.html"
source_sha256: 401d740278f220ae9e29332a754d04749bc11b9e161553f1b4275f411d30c1a5
---

# [UnityWebRequest](Networking.UnityWebRequest.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Signals that this [UnityWebRequest](Networking.UnityWebRequest.md) is no longer being used, and should clean up any resources it is using.

You must call Dispose once you have finished using a [UnityWebRequest](Networking.UnityWebRequest.md) object, regardless of whether the request succeeded or failed.  
  
For safety, it is usually a best practice to employ the [using statement](https://msdn.microsoft.com/en-us/library/yh598w02.aspx) to ensure that a [UnityWebRequest] is properly cleaned up in case of uncaught exceptions.

```csharp
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class MyExampleBehaviour : MonoBehaviour
{
    public IEnumerator Start()
    {
        using (UnityWebRequest request = UnityWebRequest.Get("https://my-website.com"))
        {
            yield return request.SendWebRequest();
            Debug.Log("Server responded: " + request.downloadHandler.text);
        }
    }
}
```
