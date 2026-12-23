---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.PostWwwForm.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.PostWwwForm.html"
source_sha256: 44ccff3959297ed0610abff163a88dca6b13dc724189f6d204727f3ecfb763cc
---

# [UnityWebRequest](Networking.UnityWebRequest.md).PostWwwForm

## Declaration

```csharp
public static Networking.UnityWebRequest PostWwwForm(string uri,
string form);
```

## Declaration

```csharp
public static Networking.UnityWebRequest PostWwwForm(Uri uri,
string form);
```

### Parameters

| Parameter | Description |
| --- | --- |
| uri | The target URI to which form data will be transmitted. |
| form | An HTML form to send. |

### Returns

**UnityWebRequest**
A UnityWebRequest configured to send form data to `uri` via `POST`.

### Description

Creates a UnityWebRequest configured to send form data to a server via HTTP `POST`.

This method creates a UnityWebRequest, sets the `uri` and sets the method to `POST`. The `Content-Type` header will be set to `application/x-www-form-urlencoded` by default.  
  
This method attaches a [DownloadHandlerBuffer](Networking.DownloadHandlerBuffer.md) to the [UnityWebRequest](Networking.UnityWebRequest.md). This is for convenience, as we anticipate most users will use the [DownloadHandler](Networking.DownloadHandler.md) to check replies from the server, particularly in the case of REST APIs.  
  
The string in the `form` parameter is expected to be a preformatted HTML form. It will be escaped and sent as UTF-8 string.

```csharp
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class MyBehavior : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(Upload());
    }

    IEnumerator Upload()
    {
        using (UnityWebRequest www = UnityWebRequest.PostWwwForm("https://www.my-server.com/myapi", "field1=1&field2=value2"))
        {
            yield return www.SendWebRequest();

            if (www.result != UnityWebRequest.Result.Success)
            {
                Debug.LogError(www.error);
            }
            else
            {
                Debug.Log("Form upload complete!");
            }
        }
    }
}
```
