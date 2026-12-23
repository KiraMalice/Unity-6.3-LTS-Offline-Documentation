---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest-certificateHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest-certificateHandler.html"
source_sha256: c761dba7fa0a582bdbd85d0e74d90666571e62e6b6becd5924a211b85fc342ca
---

# [UnityWebRequest](Networking.UnityWebRequest.md).certificateHandler

## Declaration

```csharp
public Networking.CertificateHandler certificateHandler;
```

### Description

Holds a reference to a [CertificateHandler](Networking.CertificateHandler.md) object, which manages certificate validation for this [UnityWebRequest](Networking.UnityWebRequest.md).

Setting this property to `null` makes the platform use the default certificate validation, which will validate certificates against a root certificate authority store (most commonly Operating System store).  
  
Not all platforms support certificate validation callbacks. See [CertificateHandler](Networking.CertificateHandler.md) for a list of supported platforms.  
  
This property cannot be changed after calling [SendWebRequest](Networking.UnityWebRequest.SendWebRequest.md).  
  
*Default value:* `null`.
