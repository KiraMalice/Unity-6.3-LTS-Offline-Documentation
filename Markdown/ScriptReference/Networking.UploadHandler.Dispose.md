---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UploadHandler.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UploadHandler.Dispose.html"
source_sha256: 95d3d50f1d9f4223a0f1b83eff3ff9688e84436a13e7b58431bf008003e64c75
---

# [UploadHandler](Networking.UploadHandler.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Signals that this [UploadHandler](Networking.UploadHandler.md) is no longer being used, and should clean up any resources it is using.

This method must be called once you have finished using an [UploadHandler](Networking.UploadHandler.md) object.  
  
For convenience, [UnityWebRequest](Networking.UnityWebRequest.md) exposes the [UnityWebRequest.disposeUploadHandlerOnDispose](Networking.UnityWebRequest-disposeUploadHandlerOnDispose.md) property, which will automatically call this method when [UnityWebRequest.Dispose](Networking.UnityWebRequest.Dispose.md) is called.  
  
If you elect not to use [UnityWebRequest.disposeUploadHandlerOnDispose](Networking.UnityWebRequest-disposeUploadHandlerOnDispose.md) (by setting it to false), then you must call Dispose on the [UploadHandler] yourself. This should only be in rare cases, such as when you wish to use the [UploadHandler](Networking.UploadHandler.md) to transmit the same data multiple times.
