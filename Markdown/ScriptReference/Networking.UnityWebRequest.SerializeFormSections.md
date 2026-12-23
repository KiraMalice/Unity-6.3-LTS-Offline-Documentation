---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.UnityWebRequest.SerializeFormSections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.UnityWebRequest.SerializeFormSections.html"
source_sha256: e1f41f0fe10d8f008fccc88b383634bf8548be2712600a0d323633eed5c12281
---

# [UnityWebRequest](Networking.UnityWebRequest.md).SerializeFormSections

## Declaration

```csharp
public static byte[] SerializeFormSections(List<IMultipartFormSection> multipartFormSections,
byte[] boundary);
```

### Parameters

| Parameter | Description |
| --- | --- |
| multipartFormSections | A List of [IMultipartFormSection](Networking.IMultipartFormSection.md) objects. |
| boundary | A unique boundary string to separate the form sections. |

### Returns

**byte[]**
A byte array of raw multipart form data.

### Description

Converts a List of IMultipartFormSection objects into a byte array containing raw multipart form data.

Additional resources: [GenerateBoundary](Networking.UnityWebRequest.GenerateBoundary.md).
