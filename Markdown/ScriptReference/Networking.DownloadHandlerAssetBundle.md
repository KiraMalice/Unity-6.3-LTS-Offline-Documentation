---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAssetBundle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAssetBundle.html"
source_sha256: c7d9a78d77b7e698fd5cdee78fb57de2495c2dcf83f47c1338fb730f51507c37
---

# DownloadHandlerAssetBundle

class in
UnityEngine.Networking

/

Inherits from:[Networking.DownloadHandler](Networking.DownloadHandler.md)

/

Implemented in:[UnityEngine.UnityWebRequestAssetBundleModule](UnityEngine.UnityWebRequestAssetBundleModule.md)

## Declaration

```csharp

```

### Description

A [DownloadHandler](Networking.DownloadHandler.md) subclass specialized for downloading [AssetBundle](AssetBundle.md)s.

This subclass streams downloaded data into Unity's AssetBundle decompression and decoding system on worker threads, providing efficient downloading and processing for [AssetBundle](AssetBundle.md) objects.  
  
The advantage to this download handler is that it can stream data to Unity's AssetBundle system. After all the data has been received, the AssetBundle is available as an [AssetBundle](AssetBundle.md) object. Only one copy of the [AssetBundle](AssetBundle.md) object is created. This reduces runtime memory allocation and the memory impact of loading the AssetBundle. It also allows AssetBundles to be partially used while not fully downloaded, so you can stream assets.  
  
All downloading and decompression occurs on worker threads, except on the Web platform.  
  
Downloaded AssetBundle data is processed by a `DownloadHandlerAssetBundle` object, which has a special `assetBundle` property to retrieve the [AssetBundle](AssetBundle.md) object.  
  
Due to the way the AssetBundle system works, all AssetBundles must have an address associated with them. Generally, this is the nominal URL at which they're located (meaning the URL before any redirects). In almost all cases, you should pass in the same URL as you passed to the UnityWebRequest. When using the High Level API (HLAPI), this is done for you.
Additional resources: [UnityWebRequestAssetBundle](Networking.UnityWebRequestAssetBundle.md)

```csharp
using UnityEngine;
using UnityEngine.Networking;
using System.Collections;

public class MyBehaviour : MonoBehaviour {
    void Start() {
        StartCoroutine(GetAssetBundle());
    }

    IEnumerator GetAssetBundle() {
        UnityWebRequest www = new UnityWebRequest("https://www.my-server.com");
        DownloadHandlerAssetBundle handler = new DownloadHandlerAssetBundle(www.url, 0);
        www.downloadHandler = handler;
        yield return www.SendWebRequest();

        if (www.result != UnityWebRequest.Result.Success) {
            Debug.Log(www.error);
        }
        else {
            // Extracts AssetBundle
            AssetBundle bundle = handler.assetBundle;
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [assetBundle](Networking.DownloadHandlerAssetBundle-assetBundle.md) | Returns the downloaded AssetBundle, or null. (Read Only) |
| [autoLoadAssetBundle](Networking.DownloadHandlerAssetBundle-autoLoadAssetBundle.md) | If true, the AssetBundle will be loaded as part of the UnityWebRequest process. If false, the AssetBundle will be loaded on demand when accessing the DownloadHandlerAssetBundle.assetBundle property. |
| [isDownloadComplete](Networking.DownloadHandlerAssetBundle-isDownloadComplete.md) | Returns true if the data downloading portion of the operation is complete. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DownloadHandlerAssetBundle](Networking.DownloadHandlerAssetBundle-ctor.md) | Standard constructor for non-cached asset bundles. |

### Protected Methods

| Method | Description |
| --- | --- |
| [GetData](Networking.DownloadHandlerAssetBundle.GetData.md) | Not implemented. Throws NotSupportedException. |
| [GetText](Networking.DownloadHandlerAssetBundle.GetText.md) | Not implemented. Throws NotSupportedException. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetContent](Networking.DownloadHandlerAssetBundle.GetContent.md) | Returns the downloaded AssetBundle, or null. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [data](Networking.DownloadHandler-data.md) | Returns the raw bytes downloaded from the remote server, or null. (Read Only) |
| [error](Networking.DownloadHandler-error.md) | Error message describing a failure that occurred inside the download handler. |
| [isDone](Networking.DownloadHandler-isDone.md) | Returns true if this DownloadHandler has been informed by its parent UnityWebRequest that all data has been received, and this DownloadHandler has completed any necessary post-download processing. (Read Only) |
| [nativeData](Networking.DownloadHandler-nativeData.md) | Provides direct access to downloaded data. |
| [text](Networking.DownloadHandler-text.md) | Convenience property. Returns the bytes from data interpreted as a UTF8 string. (Read Only) |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Networking.DownloadHandler.Dispose.md) | Signals that this DownloadHandler is no longer being used, and should clean up any resources it is using. |

### Protected Methods

| Method | Description |
| --- | --- |
| [CompleteContent](Networking.DownloadHandler.CompleteContent.md) | Callback, invoked when all data has been received from the remote server. |
| [GetNativeData](Networking.DownloadHandler.GetNativeData.md) | Provides allocation-free access to the downloaded data as a NativeArray. |
| [GetProgress](Networking.DownloadHandler.GetProgress.md) | Callback, invoked when UnityWebRequest.downloadProgress is accessed. |
| [ReceiveContentLengthHeader](Networking.DownloadHandler.ReceiveContentLengthHeader.md) | Callback, invoked with a Content-Length header is received. |
| [ReceiveData](Networking.DownloadHandler.ReceiveData.md) | Callback, invoked as data is received from the remote server. |
