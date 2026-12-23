---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.CertificateHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.CertificateHandler.html"
source_sha256: 4bbe7ea652014b74fbc8eaf92c4b8fe07dcf1ab2e2abfa738525b25316a85baa
---

# CertificateHandler

class in
UnityEngine.Networking

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

## Declaration

```csharp

```

### Description

Responsible for rejecting or accepting certificates received on https requests.

**Note**: Custom certificate validation is currently implemented for Android, iOS, tvOS, visionOS, and desktop platforms only.
To trust certificates on iOS, tvOS, and visionOS platforms, enable arbitrary loads either by enabling unsecured HTTP in Player Settings or explicitly in Info.plist file. For more information, refer to [Apple documentation](https://developer.apple.com/documentation/bundleresources/information_property_list/nsapptransportsecurity/nsallowsarbitraryloads?language=objc).

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Networking.CertificateHandler.Dispose.md) | Signals that this [CertificateHandler] is no longer being used, and should clean up any resources it is using. |

### Protected Methods

| Method | Description |
| --- | --- |
| [ValidateCertificate](Networking.CertificateHandler.ValidateCertificate.md) | Callback, invoked for each leaf certificate sent by the remote server. |
