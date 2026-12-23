---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-disposeCertificateHandlerOnDispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-disposeCertificateHandlerOnDispose.html"
source_sha256: 07dbb9b3675634631faa2184568b8599cf012177230e532259422d8d418a6b33
---

# [UnityWebRequest](Networking.UnityWebRequest.md).disposeCertificateHandlerOnDispose

## Declaration

```csharp
public bool disposeCertificateHandlerOnDispose;
```

### Description

If true, any [CertificateHandler](Networking.CertificateHandler.md) attached to this [UnityWebRequest](Networking.UnityWebRequest.md) will have [CertificateHandler.Dispose](Networking.CertificateHandler.Dispose.md) called automatically when [UnityWebRequest.Dispose](Networking.UnityWebRequest.Dispose.md) is called.

Default: true.  
  
If no [CertificateHandler](Networking.CertificateHandler.md) is attached to this [UnityWebRequest](Networking.UnityWebRequest.md), this property has no effect.
