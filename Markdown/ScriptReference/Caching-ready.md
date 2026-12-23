---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Caching-ready.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Caching-ready.html"
source_sha256: 7f02e708a2e7be021553d69462180a626b4d8491dfc068cbc85f35a0140878af
---

# [Caching](Caching.md).ready

## Declaration

```csharp
public static bool ready;
```

### Description

Returns true if Caching system is ready for use.

```csharp
using System.Collections;
using UnityEngine;
using UnityEngine.Networking;

public class Example : MonoBehaviour
{
    IEnumerator IsCachingReadyExample(string uri)
    {
        //Using this conditional says we want to wait for our Caching system to be ready before trying to download bundles
        while (!Caching.ready)
        {
            yield return null;
        }
        //Download the bundle
        UnityWebRequest request = UnityWebRequestAssetBundle.GetAssetBundle(uri);
        yield return request.SendWebRequest();
        AssetBundle bundle = DownloadHandlerAssetBundle.GetContent(request);

        //Do something with the AssetBundle...

        //Unload the AssetBundle
        bundle.Unload(true);
    }
}
```
