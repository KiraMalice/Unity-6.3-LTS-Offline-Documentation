---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.MultipartFormDataSection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.MultipartFormDataSection.html"
source_sha256: b0cc934daad1c63352255214f51dcc925264a0cc4308ecff32e5a96b3721c2df
---

# MultipartFormDataSection

class in
UnityEngine.Networking

/

Implemented in:[UnityEngine.UnityWebRequestModule](UnityEngine.UnityWebRequestModule.md)

  

Implements interfaces:[IMultipartFormSection](Networking.IMultipartFormSection.md)

## Declaration

```csharp

```

### Description

A helper object for form sections containing generic, non-file data.

This helper object is used similarly to the [WWWForm](WWWForm.md) method [WWWForm.AddBinaryData](WWWForm.AddBinaryData.md). It is used to define non-file form sections.

### Properties

| Property | Description |
| --- | --- |
| [contentType](Networking.MultipartFormDataSection-contentType.md) | Returns the value to use in this section's Content-Type header. |
| [fileName](Networking.MultipartFormDataSection-fileName.md) | Returns a string denoting the desired filename of this section on the destination server. |
| [sectionData](Networking.MultipartFormDataSection-sectionData.md) | Returns the raw binary data contained in this section. Will not return null or a zero-length array. |
| [sectionName](Networking.MultipartFormDataSection-sectionName.md) | Returns the name of this section, if any. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MultipartFormDataSection](Networking.MultipartFormDataSection-ctor.md) | Raw data section, unnamed and no Content-Type header. |
