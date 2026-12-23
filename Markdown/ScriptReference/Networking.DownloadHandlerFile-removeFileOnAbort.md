---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerFile-removeFileOnAbort.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerFile-removeFileOnAbort.html"
source_sha256: 43a169307589c7e267130a81c2f45a720efa0b734966466618417ba308c1c1ee
---

# [DownloadHandlerFile](Networking.DownloadHandlerFile.md).removeFileOnAbort

## Declaration

```csharp
public bool removeFileOnAbort;
```

### Description

Should the created file be removed if download is aborted (manually or due to an error). Default: false.

```csharp
using System.Collections;
using System.IO;
using UnityEngine;
using UnityEngine.Networking;

public class DownloadHandlerFileSample : MonoBehaviour
{
    void Start()
    {
        StartCoroutine(Download());
    }

    IEnumerator Download()
    {
        using var uwr = new UnityWebRequest("https://unity3d.com/");
        uwr.method = UnityWebRequest.kHttpVerbGET;
        var resultFile = Path.Combine(Application.persistentDataPath, "result.txt");
        var dh = new DownloadHandlerFile(resultFile);
        dh.removeFileOnAbort = true;
        uwr.downloadHandler = dh;
        yield return uwr.SendWebRequest();
        if (uwr.result != UnityWebRequest.Result.Success)
            Debug.LogError(uwr.error);
        else
        {
            Debug.Log("Download saved to: " + resultFile);
        }
    }
}
```
