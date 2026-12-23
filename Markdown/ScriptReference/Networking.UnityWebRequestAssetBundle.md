---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequestAssetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequestAssetBundle.html"
source_sha256: 3a421aaba38ad3daf2386b87c087af08c2297c57ccb364386f49309a0889d1ef
---

# UnityWebRequestAssetBundle

class in
UnityEngine.Networking

/

Implemented in:[UnityEngine.UnityWebRequestAssetBundleModule](UnityEngine.UnityWebRequestAssetBundleModule.md)

## Declaration

```csharp

```

### Description

Helpers for downloading asset bundles using [UnityWebRequest](Networking.UnityWebRequest.md).

```csharp
using UnityEngine;
using UnityEngine.Networking;
using System.Threading.Tasks;

// This example demonstrates how to load an AssetBundle asynchronously.
public class AssetBundleLoader : MonoBehaviour
{
    // Load an AssetBundle from a URL asynchronously
    public async Task<AssetBundle> LoadAssetBundleAsync(string url)
    {
        using (UnityWebRequest request = UnityWebRequestAssetBundle.GetAssetBundle(url))
        {
            var operation = request.SendWebRequest();

            while (!operation.isDone)
                await Task.Yield();

            if (request.result != UnityWebRequest.Result.Success)
            {
                Debug.LogError($"Failed to load AssetBundle: {request.error}");
                return null;
            }

            return DownloadHandlerAssetBundle.GetContent(request);
        }
    }

    // Example usage
    public async void LoadBundle()
    {
        // Replace this with your own URL.
        // You can use python -m http.server to serve files locally.
        // Remember to first build the AssetBundle
        string bundleUrl = "http://example.com/mybundle.assetbundle";
        AssetBundle bundle = await LoadAssetBundleAsync(bundleUrl);

        if (bundle != null)
        {
            // Load assets from bundle
            GameObject prefab = bundle.LoadAsset<GameObject>("MyPrefab");
            Instantiate(prefab);

            // Remember to unload when done
            bundle.Unload(false);
        }
    }
}
```

Additional resources: [AssetBundle](AssetBundle.md), [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle.md), [GetAssetBundle](Networking.UnityWebRequestAssetBundle.GetAssetBundle.md).

### Static Methods

| Method | Description |
| --- | --- |
| [GetAssetBundle](Networking.UnityWebRequestAssetBundle.GetAssetBundle.md) | Creates a UnityWebRequest optimized for downloading a Unity Asset Bundle via HTTP GET. |
