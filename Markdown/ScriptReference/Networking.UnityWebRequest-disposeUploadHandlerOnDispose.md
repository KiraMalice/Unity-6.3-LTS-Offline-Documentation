---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-disposeUploadHandlerOnDispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-disposeUploadHandlerOnDispose.html"
source_sha256: f18217d77bfaa99c711e82df3708ebb2d5a8a73ed6c2c598255478d1bf21dbf8
---

# [UnityWebRequest](Networking.UnityWebRequest.md).disposeUploadHandlerOnDispose

## Declaration

```csharp
public bool disposeUploadHandlerOnDispose;
```

### Description

If true, any [UploadHandler](Networking.UploadHandler.md) attached to this [UnityWebRequest](Networking.UnityWebRequest.md) will have [UploadHandler.Dispose](Networking.UploadHandler.Dispose.md) called automatically when [UnityWebRequest.Dispose](Networking.UnityWebRequest.Dispose.md) is called.

Default: true.  
  
If no [UploadHandler](Networking.UploadHandler.md) is attached to this [UnityWebRequest](Networking.UnityWebRequest.md), this property has no effect.
