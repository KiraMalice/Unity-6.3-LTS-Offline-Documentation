---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.SetCertificate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.SetCertificate.html"
source_sha256: 2cd7444187e96aebdfc25b2ba76cb6d351fc9c6ba512eeb6da761cd84c42e2f0
---

# [PlayerSettings.WSA](PlayerSettings.WSA.md).SetCertificate

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static bool SetCertificate(string path,
string password);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | The relative Asset path to the Certificate file (.pfx). |
| password | The certificate password. If the certificate does not require a password, use an empty string. |

### Returns

**bool**
Returns true if Unity successfully updates the certificate. Otherwise, returns false.

### Description

Sets the certificate to use to sign the Universal Windows Platform application package.

In the Editor, Unity displays this under **Certificate** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md).
